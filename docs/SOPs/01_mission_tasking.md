# SOP 01 — Mission Tasking

**Clasificación**: NATO_RESTRICTED
**Revisión**: v1.0 · 2026-05-20

## Propósito
Definir el procedimiento por el cual la autoridad competente (JEMAD, Mando MCCE o equivalente) asigna una misión de inteligencia/ciberdefensa a la unidad operativa Atalaya.

## Inputs
- Solicitud formal en formato Mission Tasking Request (MTR)
- Cobertura legal (RoE explícitas, base jurídica)
- Restricciones operativas (timeline, jurisdicciones, partners NATO)

## Proceso (5 pasos)

1. **Recepción** — Comandante MCCE registra MTR en el sistema con clasificación STANAG 4774.
2. **Validación jurídica** — Asesoría jurídica confirma cobertura legal; sin cobertura, MTR rechazada.
3. **Validación técnica** — Lead técnico Atalaya evalúa viabilidad y recursos.
4. **Generación OPORD** — Ver SOP 02; el OPORD vincula la MTR a tools/clearance/audit_chain.
5. **Hand-off** — OPORD firmado por signing officer y asignado al operador con clearance suficiente.

## Outputs
- MTR archivada en `cases.tasking.*`
- OPORD generado con `opord_id` único
- Audit event `mission.tasking.received` + `mission.tasking.opord_issued`

## Excepciones
- MTR FLASH (< 4h): pueden saltar validación técnica detallada, pero requieren dual-auth (Comandante + JEMAD) y BDA inmediato post-acción.

## KPIs
- Tiempo medio MTR → OPORD: < 8h operacional, < 1h FLASH
- 100% MTR con cobertura legal documentada
- 100% MTR audited con hash chain íntegra
