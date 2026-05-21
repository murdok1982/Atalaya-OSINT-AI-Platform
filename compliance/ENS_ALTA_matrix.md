# Atalaya — Cumplimiento ENS Alta (RD 311/2022)

Esquema Nacional de Seguridad categoría ALTA aplicable a sistemas que procesan información clasificada o de impacto alto sobre servicios esenciales.

## Cobertura por marco de medidas

### `org` — Marco organizativo (4 medidas)

| Control | Descripción | Estado |
|---------|-------------|-------|
| org.1 Política de seguridad | Documentada en SECURITY.md + compliance/ | ✅ |
| org.2 Normativa de seguridad | SOPs + runbooks definidos | ✅ |
| org.3 Procedimientos de seguridad | docs/SOPs/* | ✅ |
| org.4 Proceso de autorización | OPORD template + signing officer | ⚠ Procedural |

### `op` — Marco operacional (31 medidas)

| Familia | Cobertura | Detalle |
|---------|-----------|---------|
| op.pl (Planificación) | ✅ 4/4 | Análisis riesgos + arquitectura |
| op.acc (Control de acceso) | ✅ 6/7 | JWT + MFA TOTP + scope `clearance` + RBAC roles |
| op.exp (Explotación) | ⚠ 6/9 | Audit hash-chain + monitoring + IR runbook; falta DR site |
| op.ext (Servicios externos) | ✅ 3/3 | LLM externo sólo si flag explícito |
| op.cont (Continuidad) | ⚠ 2/4 | Backups; falta DR formal |
| op.mon (Monitorización) | ✅ 4/4 | Prometheus + Grafana + structured logs |

### `mp` — Marco de protección (40 medidas)

| Familia | Cobertura | Detalle |
|---------|-----------|---------|
| mp.if (Instalaciones) | 🅽 — | Competencia operativa MCCE/cliente |
| mp.per (Personal) | ⚠ 2/4 | Currículo formativo MCCE-style; falta tracking LMS |
| mp.eq (Equipos) | ✅ 4/4 | Docker hardened + AppArmor + no-new-privileges |
| mp.com (Comunicaciones) | ✅ 9/9 | TLS 1.3 + HSTS + CSP + JWT + Trusted Hosts |
| mp.si (Soportes de información) | ⚠ 3/5 | Cifrado at-rest pendiente (LUKS host + pgcrypto col) |
| mp.sw (Aplicaciones) | ✅ 5/5 | SAST + tests + signed releases |
| mp.info (Protección información) | ✅ 8/9 | Clasificación 6-nivel + RLS roadmap + retention |
| mp.s (Servicios) | ✅ 4/4 | WAF + rate-limit + bruteforce protection |

## Resumen totales

| Total ENS Alta | ✅ | ⚠ | 🅽 | Score |
|----------------|----|----|----|------|
| **75** | 56 | 15 | 4 | **79%** |

## Brechas críticas para acreditación

1. `op.cont.2` — Plan de continuidad formal con DR site
2. `mp.si.4` — Cifrado at-rest column-level con pgcrypto
3. `mp.info.6` — Firma criptográfica STANAG 4778 sign-on-publish
4. `op.exp.10` — RLS Postgres + defense-in-depth
5. `mp.per.4` — Concienciación con tracking LMS

## Roadmap acreditación ENS Alta

- **Q3 2026**: Cerrar las 5 brechas críticas + documentar excepciones residuales
- **Q4 2026**: Auditoría informal por entidad acreditada (ej: AENOR, BSI)
- **Q1 2027**: Auditoría formal de certificación
- **Q2 2027**: Emisión declaración conformidad ENS Alta
