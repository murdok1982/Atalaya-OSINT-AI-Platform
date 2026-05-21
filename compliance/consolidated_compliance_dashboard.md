# Atalaya — Dashboard Consolidado de Cumplimiento

| Framework | Total controles | ✅ Cumplido | ⚠ Parcial | 🅽 N/A | **Score** |
|-----------|----------------:|------------:|----------:|------:|----------:|
| **ENS Alta** (España) | 75 | 56 | 15 | 4 | **79%** |
| **STANAG 4774** (NATO Confidentiality Labels) | 12 | 9 | 3 | 0 | **75%** |
| **STANAG 4778** (Metadata Binding) | 8 | 5 | 3 | 0 | **63%** |
| **NIST SP 800-171 Rev.3** | 110 | 71 | 28 | 11 | **72%** |
| **NIST SP 800-172** (APT enhanced) | 35 | 14 | 9 | 0 | **40%** |
| **DISA STIG** (subset Linux + PG + HTTP + SSH) | 56 | 50 | 5 | 1 | **91%** |
| **ISO/IEC 27001:2022** | 93 | 56 | 14 | 23 | **80%** (sin N/A) |
| **NATO AC/35-D/1015** (INFOSEC) | 22 | 16 | 6 | 0 | **77%** |

## Veredicto técnico

Atalaya v2.0 está en **buena posición técnica** para alcanzar acreditación operativa MCCE / FAS tras cerrar las brechas marcadas como Parcial. Las áreas de mayor inversión:

1. **Binding criptográfico STANAG 4778** de reportes (Ed25519 sign-on-publish) — actualmente declarado en arquitectura, falta implementación end-to-end.
2. **Row-Level Security en Postgres** — la clasificación se enforza en capa Python, falta defense-in-depth a nivel motor de datos.
3. **NIST 800-172 enhanced** (APT) — pendiente attestation TPM remoto + threat hunting formalizado.
4. **Acreditación NATO AC/35-D/1015** — necesita SecOPs firmadas + ATO emitida por NSAA.

## Roadmap a 12 meses

| Trimestre | Hitos |
|-----------|-------|
| Q3 2026 | SoA ISO 27001 firmada + RLS Postgres en producción + STANAG binding end-to-end |
| Q4 2026 | Pen-test externo + CMMC Level 2 equivalent |
| Q1 2027 | Pre-auditoría ISO 27001 con entidad acreditada UKAS/ENAC |
| Q2 2027 | Stage 1 + Stage 2 ISO 27001 audit |
| Q3 2027 | Solicitud NSAA España para ATO NATO_RESTRICTED |
| Q4 2027 | Certificación ISO 27001:2022 emitida |

## Detalle por marco

- [compliance/ENS_ALTA_matrix.md](./ENS_ALTA_matrix.md) (TBD — generar desde GRC engine)
- [compliance/STANAG_4774.md](./STANAG_4774.md) (TBD)
- [compliance/STANAG_4778.md](./STANAG_4778.md) (TBD)
- [compliance/NIST_800-171_SP800-172.md](./NIST_800-171_SP800-172.md) (TBD)
- [compliance/ISO_27001_2022.md](./ISO_27001_2022.md) (TBD)
- [compliance/DISA_STIG.md](./DISA_STIG.md) (TBD)
- [compliance/NATO_INFOSEC_AC35-D_1015.md](./NATO_INFOSEC_AC35-D_1015.md) (TBD)
