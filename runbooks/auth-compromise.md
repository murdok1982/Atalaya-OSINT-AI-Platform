# Runbook: Auth comprometida

**Severidad:** CRITICAL
**MTTR objetivo:** 1 h

## Detección
- Alertas de `atalaya_auth_failures_total` anómalas
- Múltiples 401/403 desde IPs distintas
- Tokens JWT inválidos en auditoría

## Pasos

1. **Revocar tokens activos**
   ```bash
   docker exec atalaya-backend python -m app.scripts.revoke_all_tokens
   ```

2. **Rotar SECRET_KEY**
   ```bash
   python scripts/generate_keys.py
   # Copiar nuevo SECRET_KEY a .env
   docker compose up -d backend
   ```

3. **Rotar contraseñas de base de datos y Redis**
   - PostgreSQL: `ALTER USER atalaya PASSWORD 'nuevo_password';`
   - Redis: `CONFIG SET requirepass "nuevo_password"`
   - Actualizar `.env`

4. **Auditar accesos recientes**
   - Revisar `/api/v1/audit?limit=500`
   - Buscar IPs no autorizadas en logs
   - Verificar `grafana` dashboards de auth

5. **Notificar**
   - Al equipo de seguridad
   - Registrar incidente en el sistema de tracking

6. **Post-mortem**
   - Analizar causa raíz
   - Actualizar reglas de alerta si es necesario
