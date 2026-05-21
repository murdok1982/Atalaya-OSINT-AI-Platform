# SOP 04 — Black Operations (Autorizadas)

**Clasificación**: NATO_SECRET
**Revisión**: v1.0 · 2026-05-20

> Operaciones que tocan sistemas o información de terceros. Requieren cobertura legal explícita, RoE firmadas por JEMAD y validación jurídica previa.

## Pre-requisitos absolutos

1. OPORD con dual signature (Comandante MCCE + JEMAD)
2. RoE explícitas con `authorized_targets` listados nominalmente
3. Cobertura legal documentada (Anexo G del OPORD)
4. Clearance operador ≥ NATO_CONFIDENTIAL
5. Dual-MFA en el momento de ejecución (operador + supervisor)
6. MicroVM mandatoria — ningún tool ejecuta en host

## Catálogo de actividades permisibles

| Actividad | Clearance mín. | MicroVM | Dual-MFA |
|-----------|---------------|---------|----------|
| Reconocimiento autorizado (nmap, masscan, nuclei) sobre target del OPORD | CONFIDENTIAL | Sí | Sí |
| Vulnerability validation (sqlmap, nuclei) sobre target del OPORD | CONFIDENTIAL | Sí | Sí |
| Adversary emulation (purple, T-IDs autorizados) | CONFIDENTIAL | Sí | Sí |
| Cyber threat assessment post-engagement | SECRET | Sí | Sí |

## Técnicas SIEMPRE prohibidas

Aunque el OPORD las liste, las siguientes técnicas requieren autorización adicional a nivel ministerial:
- T1485 Data destruction
- T1486 Ransomware-like encryption
- T1488 Data manipulation persistente
- T1490 Inhibit recovery
- T1491 Defacement
- T1499 / T1498 DoS de cualquier tipo
- T1561 Disk wipe

## Workflow

1. Operador verifica `opord_id` activo y validez temporal
2. Operador inicia sesión con MFA primario + secundario
3. Operador abre Operation linked-to-OPORD en frontend
4. Cada tool invocada pasa por `gatekeeper.request_approval(tool, params, channel='clean')`
5. Tool ejecuta en MicroVM efímera, resultado vuelve por vsock
6. Audit registra inicio, params (sin contenido sensible), outcome
7. BDA escrito ≤ 24h post-cierre
8. Lessons learned ≤ 72h

## Escalado obligatorio
- Hallazgo de presencia adversaria → pausa + SOP 06
- Daño colateral sospechado → pausa + asesoría jurídica
- Pérdida de control sobre tool → kill switch MicroVM + IR
