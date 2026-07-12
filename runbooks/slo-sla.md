# SLO / SLA — Atalaya OSINT Platform

## Service Level Objectives

| Métrica | SLO | Medición | Ventana |
|---------|-----|----------|---------|
| Disponibilidad API | ≥ 99.9% | `(total - 5xx) / total` | 30d |
| p95 latencia endpoints críticos | ≤ 500 ms | `histogram_quantile(0.95, rate(...))` | 7d |
| p99 latencia endpoints críticos | ≤ 2 s | `histogram_quantile(0.99, rate(...))` | 7d |
| Tasa de éxito de jobs | ≥ 95% | `completed / (completed + failed)` | 7d |
| Tiempo de respuesta health check | ≤ 200 ms p99 | `atalaya_http_request_duration_seconds` | 7d |

## Service Level Agreement

| Indicador | Target | Consecuencia |
|-----------|--------|--------------|
| MTTR incidentes P1 (criticos) | ≤ 2 h | Post-mortem obligatorio |
| MTTR incidentes P2 (altos) | ≤ 8 h | Revisión de causa raíz |
| MTTR incidentes P3 (medios) | ≤ 48 h | Ticket en backlog |
| RPO (pérdida máxima de datos) | 24 h | Backup diario |
| RTO (recuperación) | 4 h | DR runbook |
| Ventana de mantenimiento | 02:00–04:00 UTC | Notificar 48 h antes |

## Burn Rate

| SLO | Error Budget (30d) | Alerta si burn rate > |
|-----|--------------------|----------------------|
| 99.9% | 43.2 min | 2x en 1h (quema 5%) |

## Dashboard

Las métricas se visualizan en Grafana:
- **Disponibilidad**: panel `API Availability` en `atalaya-overview`
- **Latencia**: panel `API Latency (p50/p95/p99)`
- **Jobs**: panel `Job Success Rate`
