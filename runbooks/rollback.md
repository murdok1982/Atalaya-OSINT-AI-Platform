# Runbook: Rollback de deployment

**Severidad:** HIGH
**MTTR objetivo:** 20 min

## Detección
- Incidente post-deployment
- Pruebas automáticas fallan en producción
- Usuarios reportan regresión funcional

## Pasos

1. **Identificar el commit a revertir**
   ```bash
   git log --oneline -10
   ```

2. **Revertir el cambio**
   ```bash
   git revert <commit-hash> --no-edit
   git push origin main
   ```

3. **Rebuild y redeploy**
   ```bash
   docker compose build backend frontend
   docker compose up -d backend frontend
   ```

4. **Verificar salud**
   ```bash
   curl http://localhost:8000/health
   curl http://localhost:3000
   ```

5. **Monitorear**
   - Verificar alertas no se disparan
   - Revisar métricas de error durante 10 min

6. **Post-mortem**
   - Analizar por qué no se detectó en staging
   - Añadir test de regresión si aplica
   - Actualizar CI si es necesario
