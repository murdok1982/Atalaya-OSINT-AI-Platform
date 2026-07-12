# Runbook: Degradación de API

**Severidad:** HIGH
**MTTR objetivo:** 1 h

## Detección
- Alerta `HighAPIErrorRate` (>5% 5xx)
- Alerta `HighAPILatency` (p95 > 2s)
- Usuarios reportan lentitud o errores

## Pasos

1. **Verificar health endpoints**
   ```bash
   curl http://localhost:8000/health
   curl http://localhost:8000/health/ready
   ```

2. **Revisar métricas**
   - `atalaya_database_up`
   - `atalaya_redis_up`
   - `atalaya_http_request_duration_seconds`
   - `atalaya_queue_depth`

3. **Revisar logs**
   ```bash
   docker compose logs backend --tail=200
   ```

4. **Escalar horizontalmente**
   ```bash
   docker compose up -d --scale backend=3
   ```

5. **Verificar pool de conexiones**
   - DB: `SHOW max_connections;`
   - Redis: `CLIENT LIST`

6. **Si el problema persiste**
   - Identificar endpoint problemático por métricas
   - Revisar si hay un deployment reciente (`git log --oneline -10`)
   - Considerar rollback:
     ```bash
     git revert HEAD
     docker compose up -d --build backend
     ```

7. **Restaurar servicio**
   - Verificar health check pasa
   - Monitorear 5 min antes de dar por resuelto
