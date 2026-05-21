# SOP 05 — Battle Damage Assessment (BDA) Reporting

**Clasificación**: NATO_RESTRICTED
**Revisión**: v1.0 · 2026-05-20

## Propósito
Documentar de forma estructurada el resultado, efecto y lecciones aprendidas de cada operación cerrada en Atalaya. Exigible al T+24h post-cierre.

## Estructura del BDA

1. **Cabecera** — opord_id, operation_id, classification STANAG 4774
2. **Resumen ejecutivo** — 3-5 frases
3. **Cronología** — eventos clave con timestamps + audit refs
4. **Resultados técnicos** — tools usadas, MITRE T-IDs ejecutadas, hallazgos
5. **Effects achieved** — objetivos conseguidos vs planeados (escala 0-5)
6. **Collateral / unintended effects** — efectos no previstos, daños colaterales
7. **Lessons learned** — qué funcionó, qué no, recomendaciones
8. **Recomendaciones de follow-up** — siguientes operaciones sugeridas

## Generación técnica

```bash
# Operador inicia BDA
curl -X POST https://atalaya.local/api/v1/reports/bda \
     -H "Authorization: Bearer $TOKEN" \
     -d '{"opord_id": "...", "operation_id": "..."}'

# Sistema autocompleta: cronología desde audit log, MITRE T-IDs detectadas,
# usage stats LLM (sin contenido). Operador completa secciones cualitativas.

# Firma & publicación
curl -X POST https://atalaya.local/api/v1/reports/{bda_id}/sign \
     -H "Authorization: Bearer $TOKEN"
```

## Firma criptográfica

- Ed25519 sobre payload canónico (sort_keys, no whitespace, ASCII-safe)
- STANAG 4778 binding con metadata (originator MCCE-ESP, releasability, caveats)
- Audit event `bda.signed` + key fingerprint registrado

## Distribución
- Comandante MCCE: completo
- JEMAD: resumen ejecutivo + recomendaciones (clasificación adjusted)
- SOC blue: lessons learned técnicas

## KPIs
- 100% operaciones cerradas con BDA en T+24h
- 100% BDA firmados STANAG 4778
- ≥ 90% BDA con lessons learned integradas al knowledge base en T+72h
