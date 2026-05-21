# SOP 06 — Incident Response

**Clasificación**: NATO_RESTRICTED
**Revisión**: v1.0 · 2026-05-20

## Activación
- Alerta CRITICAL en SIEM / Suricata / EDR
- Audit chain rota (hash mismatch)
- Comportamiento anómalo del LLM (NeMo guardrails trigger)
- Reporte manual del operador

## Fases NIST 800-61

### 1. Preparación
- IR Lead designado 24/7 + IR backup
- Playbooks pre-aprobados (esta carpeta + runbooks/)
- Forensic kit en MicroVM lista para deploy

### 2. Detección & Análisis
- IR Lead recibe paging (Spectre C2 + canal interno)
- Triage en ≤ 15 min: severity (LOW/HIGH/CRITICAL/FLASH)
- Acquisition forense con `mcce ir acquire` (memory dump + disk image + log bundle)
- Cadena de custodia STANAG 4778 inicializada

### 3. Contención
- Isolation del host afectado (`mcce ir contain --action isolate_host`)
- Revocación de tokens con JTI blacklist (Redis)
- Pause de operaciones activas que tocan el activo

### 4. Erradicación
- Identificación TTPs adversarias (MITRE ATT&CK mapping)
- Limpieza de persistencia + IoCs en MISP
- Patch / mitigación

### 5. Recuperación
- Restauración desde backup verificado pre-incidente
- Re-imaging si compromiso de root
- Re-enrollment MFA si credenciales sospechadas

### 6. Lessons learned (post-mortem)
- ≤ 7 días post-incidente
- BDA específico del incidente
- Updates a runbooks, SIEM rules, AppArmor profiles

## Severity → Response time

| Severity | Triage | Contención | Erradicación |
|----------|--------|------------|--------------|
| LOW | 4h | 24h | 7d |
| HIGH | 1h | 4h | 24h |
| CRITICAL | 15min | 1h | 8h |
| FLASH | inmediato | 30min | 4h |

## Escalado externo
- Datos personales afectados → AEPD ≤ 72h (RGPD art. 33)
- Información NATO → NATO ACE-CERT canal autenticado ≤ 4h
- Infraestructura crítica → CCN-CERT inmediato

## Hand-off entre turnos
Ver `runbooks/incident_handler_handoff.md` (heredado del patrón MCCE).
