# SOP 02 — OPORD Generation

**Clasificación**: NATO_RESTRICTED
**Revisión**: v1.0 · 2026-05-20

## Propósito
Generar la Operations Order (OPORD) que autoriza formalmente una operación de inteligencia o ciberdefensa dentro de Atalaya.

## Estructura del OPORD (formato OTAN STANAG 2014 adaptado)

1. **Situation** — actores adversarios identificados, friendly forces, contexto político
2. **Mission** — frase única 5W (who/what/when/where/why)
3. **Execution** — concept of operations, tasks, RoE explícitas
4. **Service support** — clearance mínima operador, dual-MFA, MicroVM
5. **Command & Signal** — succession, reporting cadenced, comms channels

## RoE — campos obligatorios

- `authorized_techniques`: lista MITRE T-IDs explícitamente permitidos
- `prohibited_techniques`: MITRE T-IDs prohibidos (siempre incluye T1485, T1486, T1491, T1499, T1565)
- `authorized_targets`: assets/CIDR/FQDN explícitos con base legal documentada
- `target_exclusions`: cualquier sistema fuera del scope
- `escalation_triggers`: condiciones que requieren pausa + escalado

## Workflow técnico

1. Operador autorizado abre OPORD draft en `/api/v1/cases/opord` con clasificación inicial
2. Comandante MCCE revisa, firma `signature_block[0]` (Ed25519)
3. JEMAD revisa, firma `signature_block[1]` y se emite `opord_id`
4. STANAG 4778 binding generado sobre el YAML canónico del OPORD
5. OPORD publicado; operadores con clearance suficiente pueden vincular operaciones

## Outputs
- `opord_id` válido con dual signature
- Audit events `opord.created`, `opord.signed_by_commander`, `opord.signed_by_jemad`, `opord.published`

## Validez temporal
- `effective_from` / `effective_until` obligatorios
- Sin uso después de `effective_until` (gate en gatekeeper)
