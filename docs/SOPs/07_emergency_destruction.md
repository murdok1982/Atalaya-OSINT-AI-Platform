# SOP 07 — Emergency Destruction

**Clasificación**: NATO_SECRET
**Revisión**: v1.0 · 2026-05-20

> Procedimiento de destrucción de claves y datos clasificados ante compromiso físico inminente. **IRREVERSIBLE**. Solo activable bajo criterios estrictos.

## Criterios de activación

- [ ] Compromiso físico confirmado o inminente del nodo (intrusión, captura, evacuación forzada)
- [ ] Intrusión lateral con escalation a root confirmada que contención normal no contiene
- [ ] Orden directa de JEMAD o autoridad delegada con código de autorización válido
- [ ] Sensor anti-tamper disparado (auto-trigger)

## NO activar si
- Error operativo sin evidencia de compromiso
- Sospecha sin confirmación
- Vulnerabilidad sin explotación demostrada

## Niveles

### Nivel 1 — Claves y secretos
- Master signing key Ed25519 → shredded
- JWT secrets → reset + revoke all sessions
- MFA encryption key → wiped + reset
- LUKS keyslots → killSlot
- Audit log preserved para forensia

### Nivel 2 — Datos clasificados
- Postgres reformat (datos clasificados perdidos)
- MISP local volume destroyed
- Reportes archivados shredded
- Audit log local destruido (testigos: hash en papel + sink remoto)

### Nivel 3 — Crypto-erasure total
- Si NVMe: `nvme format --ses=1 --force`
- Si SATA SSD: ATA Secure Erase con hdparm
- LUKS keyslots 0-7 killed
- `blkdiscard` sobre devices
- DoD 5220.22-M 3-pass sobre HDD mecánicos
- Cold-boot RAM mitigation: kexec a wipe kernel + fallback Python mlock+urandom

## Salvaguardas anti-misuse
- Código autorización generado en key ceremony, distribuido a 5 portadores con Shamir 3-of-5
- No hay `sudo NOPASSWD` para `emergency-destroy`
- Audit pre-destrucción enviado a SIEM remoto antes de ejecutar
- Dry-run obligatorio antes de cualquier nivel

## Post-destrucción
- Reportar a cadena de mando inmediatamente
- Preservar testigos físicos (papel con hash audit final, sobre con código consumido)
- Hand-off al equipo de recuperación
- Acta firmada por todos los presentes

Ver `runbooks/emergency_destruction.md` para comandos exactos por nivel.
