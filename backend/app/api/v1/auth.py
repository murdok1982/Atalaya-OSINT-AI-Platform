from __future__ import annotations

import ipaddress
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Request, Response, status, Header
from sqlalchemy import select, update

from app.api.deps import AdminUser, CurrentUser, DBSession, get_token_blacklist
from app.core.audit import AuditAction, AuditContext, log_audit
from app.core.bruteforce import BruteForceProtector
from app.core.config import settings
from app.core.events_bus import EventType, AtalayaEvent, event_bus
from app.core.mfa import (
    encrypt_secret,
    generate_secret,
    issue_mfa_ticket,
    provisioning_uri,
    verify_code,
    verify_mfa_ticket,
)
from app.core.security import (
    create_token_pair,
    get_password_hash,
    validate_password_strength,
    verify_password,
    verify_token,
)
from app.models.user import User
from app.schemas.user import (
    LoginRequest,
    LoginResponse,
    MfaEnableRequest,
    MfaSetupResponse,
    MfaVerifyRequest,
    PasswordChange,
    Token,
    TokenRefresh,
    UserCreate,
    UserResponse,
)

router = APIRouter()


def _set_auth_cookies(response: Response, token_pair) -> None:
    response.set_cookie(
        key="access_token",
        value=token_pair.access_token,
        httponly=True,
        secure=settings.is_production,
        samesite="lax",
        max_age=token_pair.expires_in,
        path="/",
    )
    response.set_cookie(
        key="refresh_token",
        value=token_pair.refresh_token,
        httponly=True,
        secure=settings.is_production,
        samesite="lax",
        max_age=token_pair.expires_in * 60,
        path="/api/v1/auth",
    )


async def _issue_tokens_for(user: User, request: Request, response: Response, db, client_ip: str) -> LoginResponse:
    """Common path: emit access+refresh tokens as HttpOnly cookies, log audit, publish event."""
    await db.execute(
        update(User)
        .where(User.id == user.id)
        .values(last_login=datetime.now(timezone.utc), last_ip=client_ip)
    )
    await db.commit()

    BruteForceProtector.record_success(user.username, client_ip)

    token_pair = create_token_pair(
        user_id=user.id,
        scopes=user.scopes,
        classification=getattr(user, "classification", "UNCLASSIFIED"),
    )

    _set_auth_cookies(response, token_pair)

    await log_audit(
        AuditContext(
            user_id=user.id,
            action=AuditAction.LOGIN,
            resource_type="user",
            resource_id=user.id,
            ip_address=client_ip,
            request_id=getattr(request.state, "request_id", ""),
            success=True,
            details={
                "session_id": token_pair.session_id,
                "mfa": bool(getattr(user, "mfa_enabled", False)),
            },
        ),
        db=db,
    )

    await event_bus.publish(AtalayaEvent(
        event_type=EventType.USER_LOGIN,
        source="auth-service",
        data={"user_id": user.id, "username": user.username, "ip": client_ip},
        tenant_id=getattr(request.state, "tenant_id", ""),
    ))

    return LoginResponse(
        mfa_required=False,
        access_token=token_pair.access_token,
        refresh_token=token_pair.refresh_token,
        token_type=token_pair.token_type,
        expires_in=token_pair.expires_in,
    )


@router.post("/login", response_model=LoginResponse)
async def login(
    request: Request,
    body: LoginRequest,
    db: DBSession,
    response: Response,
) -> LoginResponse:
    client_ip = request.client.host if request.client else "unknown"

    if BruteForceProtector.is_locked(body.username):
        remaining = BruteForceProtector.get_remaining_attempts(body.username)
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Account temporarily locked. Remaining attempts: {remaining}",
        )

    result = await db.execute(select(User).where(User.username == body.username))
    user = result.scalar_one_or_none()

    if not user or not verify_password(body.password, user.hashed_password):
        BruteForceProtector.record_failure(body.username, client_ip)
        remaining = BruteForceProtector.get_remaining_attempts(body.username)

        await log_audit(
            AuditContext(
                user_id="unknown",
                action=AuditAction.LOGIN,
                resource_type="user",
                resource_id=body.username,
                ip_address=client_ip,
                request_id=getattr(request.state, "request_id", ""),
                success=False,
                error_message="Invalid credentials",
            ),
            db=db,
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid credentials. Remaining attempts: {remaining}",
        )

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Account is deactivated")

    if getattr(user, "mfa_enabled", False) and getattr(user, "mfa_secret", None):
        ticket = issue_mfa_ticket(user.id, scopes=user.scopes)
        await log_audit(
            AuditContext(
                user_id=user.id,
                action=AuditAction.LOGIN,
                resource_type="user",
                resource_id=user.id,
                ip_address=client_ip,
                request_id=getattr(request.state, "request_id", ""),
                success=True,
                details={"step": "password_ok_mfa_pending"},
            ),
            db=db,
        )
        return LoginResponse(mfa_required=True, mfa_ticket=ticket)

    return await _issue_tokens_for(user, request, response, db, client_ip)


@router.post("/mfa/verify", response_model=LoginResponse)
async def mfa_verify(
    request: Request,
    body: MfaVerifyRequest,
    db: DBSession,
    response: Response,
) -> LoginResponse:
    """Second leg of login: exchange ``mfa_ticket`` + TOTP for an access token."""
    client_ip = request.client.host if request.client else "unknown"
    try:
        payload = verify_mfa_ticket(body.mfa_ticket)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired MFA ticket",
        )

    user = (
        await db.execute(select(User).where(User.id == payload["sub"]))
    ).scalar_one_or_none()
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    if not getattr(user, "mfa_enabled", False) or not getattr(user, "mfa_secret", None):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="MFA not enabled for user")

    if not verify_code(user.mfa_secret, body.code):
        BruteForceProtector.record_failure(user.username, client_ip)
        await log_audit(
            AuditContext(
                user_id=user.id,
                action=AuditAction.LOGIN,
                resource_type="user",
                resource_id=user.id,
                ip_address=client_ip,
                request_id=getattr(request.state, "request_id", ""),
                success=False,
                error_message="Invalid MFA code",
            ),
            db=db,
        )
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid MFA code")

    return await _issue_tokens_for(user, request, response, db, client_ip)


@router.post("/mfa/setup", response_model=MfaSetupResponse)
async def mfa_setup(user: CurrentUser) -> MfaSetupResponse:
    """Generate a fresh TOTP secret and otpauth URI. The secret is NOT yet
    persisted — call ``/mfa/enable`` with a valid code from the authenticator
    app to bind it to the account.
    """
    secret = generate_secret()
    return MfaSetupResponse(
        secret=secret,
        otpauth_uri=provisioning_uri(secret, account=user.username),
    )


@router.post("/mfa/enable", status_code=status.HTTP_204_NO_CONTENT)
async def mfa_enable(
    request: Request,
    body: MfaEnableRequest,
    user: CurrentUser,
    db: DBSession,
) -> None:
    """Bind a previously-generated TOTP secret to the user.

    Expects ``X-MFA-Secret`` header (plaintext from /mfa/setup) plus a code that
    matches it. Stores the secret encrypted at rest.
    """
    raw_secret = request.headers.get("x-mfa-secret", "").strip()
    if not raw_secret or not body.code:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Missing secret or code")

    encrypted = encrypt_secret(raw_secret)
    if not verify_code(encrypted, body.code):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Code does not match secret")

    await db.execute(
        update(User).where(User.id == user.id).values(mfa_enabled=True, mfa_secret=encrypted)
    )
    await db.commit()

    await log_audit(
        AuditContext(
            user_id=user.id,
            action=AuditAction.UPDATE,
            resource_type="user",
            resource_id=user.id,
            ip_address=request.client.host if request.client else "",
            request_id=getattr(request.state, "request_id", ""),
            details={"mfa": "enabled"},
        ),
        db=db,
    )


@router.post("/mfa/disable", status_code=status.HTTP_204_NO_CONTENT)
async def mfa_disable(
    request: Request,
    body: MfaEnableRequest,
    user: CurrentUser,
    db: DBSession,
) -> None:
    """Disable MFA for the current user. Requires a valid current code as proof
    of possession (prevents an attacker with a stolen access token from turning
    MFA off silently).
    """
    if not getattr(user, "mfa_enabled", False) or not getattr(user, "mfa_secret", None):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="MFA not enabled")

    if not verify_code(user.mfa_secret, body.code):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid MFA code")

    await db.execute(
        update(User).where(User.id == user.id).values(mfa_enabled=False, mfa_secret=None)
    )
    await db.commit()

    await log_audit(
        AuditContext(
            user_id=user.id,
            action=AuditAction.UPDATE,
            resource_type="user",
            resource_id=user.id,
            ip_address=request.client.host if request.client else "",
            request_id=getattr(request.state, "request_id", ""),
            details={"mfa": "disabled"},
        ),
        db=db,
    )


@router.post("/refresh", response_model=Token)
async def refresh(
    body: TokenRefresh,
    response: Response,
    request: Request,
    db: DBSession,
) -> Token:
    refresh_token_str = body.refresh_token or request.cookies.get("refresh_token", "")
    if not refresh_token_str:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token required")
    try:
        payload = verify_token(refresh_token_str)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    if payload.type != "refresh":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")

    blacklist = await get_token_blacklist()
    if await blacklist.is_blacklisted(payload.jti):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has been revoked")

    result = await db.execute(select(User).where(User.id == payload.sub))
    user = result.scalar_one_or_none()
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    token_pair = create_token_pair(
        user_id=user.id,
        scopes=user.scopes,
        session_id=payload.sid,
    )

    await blacklist.add(payload.jti, payload.exp.timestamp() if payload.exp else 0)

    _set_auth_cookies(response, token_pair)

    return Token(
        access_token=token_pair.access_token,
        refresh_token=token_pair.refresh_token,
        token_type=token_pair.token_type,
        expires_in=token_pair.expires_in,
    )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    request: Request,
    user: CurrentUser,
    db: DBSession,
    response: Response,
    body: TokenRefresh | None = None,
) -> None:
    """Revoke the current access token and (if supplied) the paired refresh.

    Always returns 204 — token parsing failures are silenced to avoid leaking
    information about token validity to a logged-out client.
    """
    blacklist = await get_token_blacklist()

    auth_header = request.headers.get("authorization", "")
    sid = ""
    if auth_header.startswith("Bearer "):
        access_token = auth_header[7:]
        try:
            payload = verify_token(access_token)
            sid = payload.sid or ""
            await blacklist.add(payload.jti, payload.exp.timestamp() if payload.exp else 0)
        except ValueError:
            pass

    # Blacklist the refresh token as well when the client provides it.
    if body and body.refresh_token:
        try:
            rpayload = verify_token(body.refresh_token)
            if rpayload.type == "refresh" and rpayload.sub == user.id:
                await blacklist.add(
                    rpayload.jti, rpayload.exp.timestamp() if rpayload.exp else 0
                )
        except ValueError:
            pass

    await log_audit(
        AuditContext(
            user_id=user.id,
            action=AuditAction.LOGOUT,
            resource_type="user",
            resource_id=user.id,
            ip_address=request.client.host if request.client else "",
            request_id=getattr(request.state, "request_id", ""),
            details={"session_id": sid} if sid else {},
        ),
        db=db,
    )

    response.delete_cookie("access_token", path="/")
    response.delete_cookie("refresh_token", path="/api/v1/auth")


@router.get("/me", response_model=UserResponse)
async def get_me(user: CurrentUser) -> User:
    return user


@router.post("/change-password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(
    body: PasswordChange,
    user: CurrentUser,
    db: DBSession,
) -> None:
    if not verify_password(body.current_password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password incorrect")

    issues = validate_password_strength(body.new_password)
    if issues:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": "Password does not meet requirements", "issues": issues},
        )

    blacklist = await get_token_blacklist()
    await blacklist.add(user.id, 0)

    await db.execute(
        update(User)
        .where(User.id == user.id)
        .values(hashed_password=get_password_hash(body.new_password))
    )
    await db.commit()


async def _create_user(db, body: UserCreate, request: Request, *, created_by: str) -> User:
    issues = validate_password_strength(body.password)
    if issues:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": "Password does not meet requirements", "issues": issues},
        )

    existing = await db.execute(select(User).where(User.username == body.username))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")

    existing_email = await db.execute(select(User).where(User.email == body.email))
    if existing_email.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    user = User(
        username=body.username,
        email=body.email,
        hashed_password=get_password_hash(body.password),
        full_name=body.full_name or "",
        scopes=body.scopes or ["read:cases", "write:cases", "execute:jobs"],
        classification=getattr(body, "classification", "UNCLASSIFIED"),
        tenant_id=getattr(body, "tenant_id", "default") or "default",
        department=getattr(body, "department", None),
        phone=getattr(body, "phone", None),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    await log_audit(
        AuditContext(
            user_id=created_by,
            action=AuditAction.CREATE,
            resource_type="user",
            resource_id=user.id,
            ip_address=request.client.host if request.client else "",
            request_id=getattr(request.state, "request_id", ""),
            details={"created_username": user.username, "scopes": user.scopes,
                     "classification": user.classification},
        ),
        db=db,
    )
    return user


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(
    body: UserCreate,
    db: DBSession,
    request: Request,
    admin: AdminUser,
) -> User:
    """Admin-only user provisioning. Self-registration is forbidden in state-grade deployments.

    For the very first user use POST /auth/bootstrap-admin (only succeeds when the users
    table is empty).
    """
    return await _create_user(db, body, request, created_by=admin.id)


@router.post(
    "/bootstrap-admin",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def bootstrap_admin(
    body: UserCreate,
    db: DBSession,
    request: Request,
    x_bootstrap_token: str | None = Header(None, alias="X-Bootstrap-Token"),
) -> User:
    """One-shot endpoint: only succeeds when no users exist (fresh install).

    Creates the first superuser. Subsequent calls return 409.

    In state-grade mode, requires ``X-Bootstrap-Token`` header matching
    the ``BOOTSTRAP_ADMIN_TOKEN`` configured server-side (set in .env).
    """
    existing_any = await db.execute(select(User).limit(1))
    if existing_any.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Bootstrap already complete; use POST /auth/register (admin-only)",
        )

    client_ip = request.client.host if request.client else "unknown"

    if settings.BOOTSTRAP_ALLOWED_IPS:
        try:
            req_ip = ipaddress.ip_address(client_ip)
            allowed = any(
                req_ip in ipaddress.ip_network(cidr, strict=False)
                for cidr in settings.BOOTSTRAP_ALLOWED_IPS
            )
        except ValueError:
            allowed = False
        if not allowed:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Bootstrap not allowed from this IP",
            )

    if settings.STATE_GRADE_MODE:
        expected = settings.BOOTSTRAP_ADMIN_TOKEN
        if not expected:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Bootstrap is not configured. Set BOOTSTRAP_ADMIN_TOKEN in .env",
            )
        if not x_bootstrap_token or x_bootstrap_token != expected:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or missing X-Bootstrap-Token header",
            )

    issues = validate_password_strength(body.password)
    if issues:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": "Password does not meet requirements", "issues": issues},
        )

    admin_scopes = sorted({
        "admin", "read:cases", "write:cases", "read:reports", "write:reports",
        "read:evidence", "write:evidence", "read:entities", "write:entities",
        "read:users", "write:users", "execute:jobs", "audit:log", "system:config",
    })

    user = User(
        username=body.username,
        email=body.email,
        hashed_password=get_password_hash(body.password),
        full_name=body.full_name or "Bootstrap Admin",
        is_active=True,
        is_superuser=True,
        scopes=admin_scopes,
        classification=getattr(body, "classification", "TOP_SECRET") or "TOP_SECRET",
        tenant_id=getattr(body, "tenant_id", "default") or "default",
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    await log_audit(
        AuditContext(
            user_id=user.id,
            action=AuditAction.CREATE,
            resource_type="user",
            resource_id=user.id,
            ip_address=request.client.host if request.client else "",
            request_id=getattr(request.state, "request_id", ""),
            details={"bootstrap": True, "username": user.username},
        ),
        db=db,
    )
    return user


@router.post("/revoke-all-tokens", status_code=status.HTTP_204_NO_CONTENT)
async def revoke_all_tokens(
    user: CurrentUser,
    db: DBSession,
) -> None:
    blacklist = await get_token_blacklist()
    await blacklist.revoke_all_user_tokens(user.id, 9999999999.0)
    await db.execute(
        update(User)
        .where(User.id == user.id)
        .values(last_login=datetime.now(timezone.utc))
    )
    await db.commit()
