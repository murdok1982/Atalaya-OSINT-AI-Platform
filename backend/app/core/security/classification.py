"""Classification levels, TLP, Admiralty grading and access control helpers.

State-grade classification model aligned with:
- STANAG 4774 (NATO Confidentiality Metadata Label Syntax)
- ENS Alta (Esquema Nacional de Seguridad — España)
- US DoD CUI / classified hierarchy

The 6-level hierarchy unifies the previous fragmented enums in
``api/deps.py`` (6 levels) and the original 4-level enum here so that
all consumers share a single source of truth.
"""

from __future__ import annotations

from enum import Enum, IntEnum


class ClassificationLevel(IntEnum):
    """Hierarchical classification — higher value = more restricted."""

    UNCLASSIFIED = 0
    CUI = 1            # Controlled Unclassified Information / Difusión Limitada ES
    RESTRICTED = 2     # NATO_RESTRICTED equivalent
    CONFIDENTIAL = 3   # NATO_CONFIDENTIAL / Confidencial ES
    SECRET = 4         # NATO_SECRET / Reservado ES
    TOP_SECRET = 5     # COSMIC TOP SECRET equivalent

    @classmethod
    def from_any(cls, value: int | str | "ClassificationLevel") -> "ClassificationLevel":
        if isinstance(value, ClassificationLevel):
            return value
        if isinstance(value, int):
            return cls(value)
        norm = str(value).strip().upper().replace(" ", "_")
        try:
            return cls[norm]
        except KeyError as exc:
            raise ValueError(f"Unknown classification level: {value!r}") from exc


class TLP(str, Enum):
    """Traffic Light Protocol (FIRST.org standard)."""

    CLEAR = "TLP:CLEAR"
    GREEN = "TLP:GREEN"
    AMBER = "TLP:AMBER"
    AMBER_STRICT = "TLP:AMBER+STRICT"
    RED = "TLP:RED"


class AdmiraltyReliability(str, Enum):
    """NATO Admiralty source reliability scale (A–F)."""

    A = "A"  # Completely reliable
    B = "B"  # Usually reliable
    C = "C"  # Fairly reliable
    D = "D"  # Not usually reliable
    E = "E"  # Unreliable
    F = "F"  # Reliability cannot be judged


class AdmiraltyCredibility(IntEnum):
    """NATO Admiralty information credibility scale (1–6)."""

    ONE = 1    # Confirmed by other sources
    TWO = 2    # Probably true
    THREE = 3  # Possibly true
    FOUR = 4   # Doubtful
    FIVE = 5   # Improbable
    SIX = 6    # Truth cannot be judged


# ---------------------------------------------------------------------------
# Access helpers
# ---------------------------------------------------------------------------


def can_user_access(
    user_clearance: ClassificationLevel | int | str,
    resource_classification: ClassificationLevel | int | str,
) -> bool:
    """Return True iff the user has equal or higher clearance than the resource."""
    u = ClassificationLevel.from_any(user_clearance)
    r = ClassificationLevel.from_any(resource_classification)
    return u >= r


def enforce_classification(
    user_clearance: ClassificationLevel | int | str,
    resource_classification: ClassificationLevel | int | str,
) -> None:
    """Raise PermissionError if the user's clearance is insufficient."""
    if not can_user_access(user_clearance, resource_classification):
        u = ClassificationLevel.from_any(user_clearance)
        r = ClassificationLevel.from_any(resource_classification)
        raise PermissionError(
            f"Insufficient clearance: user={u.name}, resource={r.name}"
        )


def redact_for_clearance(
    payload: dict,
    user_clearance: ClassificationLevel | int | str,
    classification_key: str = "classification",
    redact_placeholder: str = "[REDACTED — insufficient clearance]",
) -> dict:
    """Return a shallow copy of ``payload`` with sensitive fields redacted.

    If the payload's declared classification exceeds the user's clearance,
    return only the metadata keys plus the placeholder.
    """
    declared = payload.get(classification_key, ClassificationLevel.UNCLASSIFIED)
    if not can_user_access(user_clearance, declared):
        return {
            classification_key: declared,
            "content": redact_placeholder,
        }
    return dict(payload)


__all__ = [
    "ClassificationLevel",
    "TLP",
    "AdmiraltyReliability",
    "AdmiraltyCredibility",
    "can_user_access",
    "enforce_classification",
    "redact_for_clearance",
]
