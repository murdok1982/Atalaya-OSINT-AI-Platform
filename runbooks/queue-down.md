# Runbook: Cola caída (ARQ / Redis)

**Severidad:** HIGH
**MTTR objetivo:** 30 min

## Detección
- Alerta `RedisDown`
- Jobs stuck en estado PENDING
- `/health` muestra Redis degradado

## Pasos

1. **Verificar conectividad Redis**
   ```bash
   docker compose exec redis redis-cli -a "$REDIS_PASSWORD" ping
   ```

2. **Revisar logs del worker**
   ```bash
   docker compose logs worker --tail=100
   ```

3. **Reiniciar worker**
   ```bash
   docker compose restart worker
   ```

4. **Verificar reconexión**
   - Revisar métrica `atalaya_redis_up`
   - Confirmar que jobs comienzan a ejecutarse

5. **Reprocesar dead-letter**
   - Si hay mensajes en dead-letter, revisar causa
   - Re-encolar manualmente si es seguro:
     ```bash
     docker exec atalaya-backend python -m app.jobs.reprocess_dead_letter
     ```

6. **Si Redis no recupera**
   - Verificar `docker compose logs redis`
   - Comprobar `AOF` / `RDB` en `/var/lib/redis`
   - Si es necesario, restaurar desde backup
