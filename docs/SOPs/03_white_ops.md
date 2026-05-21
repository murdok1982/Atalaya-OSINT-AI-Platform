# SOP 03 — White Operations (Defensivas)

**Clasificación**: NATO_RESTRICTED
**Revisión**: v1.0 · 2026-05-20

## Definición
Operaciones defensivas autorizadas sobre infraestructura propia o información open-source. No tocan sistemas de terceros sin consentimiento.

## Catálogo de actividades autorizadas

### OSINT (UNCLASSIFIED-RESTRICTED)
- Recolección OSINT pasiva de fuentes públicas (DNS, WHOIS, RSS, GDELT, NewsAPI)
- Análisis SOCMINT en plataformas públicas sin login automatizado
- Geo-correlación de eventos con datos abiertos

### Threat hunting (CONFIDENTIAL)
- Búsqueda IoCs en infraestructura propia
- Análisis de comportamiento en EDR + osquery
- Correlación con MISP local

### Forensia (CONFIDENTIAL)
- Análisis read-only de muestras en MicroVM
- Reverse engineering estático (radare2, binwalk)
- Análisis de manipulación de imágenes (IMINT)

### BDA & reporting (CONFIDENTIAL-SECRET)
- Generación de informes con LLM local soberano (Ollama Qwen2.5)
- Firma STANAG 4778 de productos finales
- Distribución por canales clasificados

## Reglas obligatorias

- 100% de actividad ligada a `opord_id` válido
- Tools invocadas vía gatekeeper allowlist (no exec directo)
- LLM calls: `task.classification` poblada correctamente; CONFIDENTIAL+ no toca proveedores externos
- Audit chain hash-linked sin interrupciones
- Outputs etiquetados STANAG 4774 antes de salir del perímetro

## BDA cadenced
- Sitrep T+4h
- BDA estructurado T+24h
- Lessons learned + integración a knowledge base T+72h
