<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/atalaya-banner.svg">
  <img src="docs/images/atalaya-banner.svg" alt="Atalaya OSINT AI Platform — Multi-INT Fusion" width="100%">
</picture>

<br>
<br>

<a href="#"><img src="https://img.shields.io/badge/CLASIFICACIÓN-RESTRINGIDO-darkred?style=for-the-badge" alt="Clasificación"></a>
<a href="compliance/STANAG_4774_4778.md"><img src="https://img.shields.io/badge/STANAG-4774_·_4778-1e40af?style=for-the-badge" alt="STANAG"></a>
<a href="compliance/ENS_ALTA_matrix.md"><img src="https://img.shields.io/badge/ENS-ALTA-0f172a?style=for-the-badge" alt="ENS"></a>
<a href="compliance/consolidated_compliance_dashboard.md"><img src="https://img.shields.io/badge/NIST-800--171_·_172-005ea6?style=for-the-badge" alt="NIST"></a>
<a href="https://www.python.org"><img src="https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
<br>
<a href="https://nextjs.org"><img src="https://img.shields.io/badge/Next.js-14-black.svg?style=for-the-badge&logo=next.js" alt="Next.js"></a>
<a href="#"><img src="https://img.shields.io/badge/Despliegue-AIR--GAP_ONPREM-000000?style=for-the-badge" alt="Despliegue"></a>
<a href="#"><img src="https://img.shields.io/badge/LLM-Qwen_·_Llama_LOCAL-d97706?style=for-the-badge" alt="LLM"></a>
<a href="#"><img src="https://img.shields.io/badge/8_DISCIPLINAS-MULTI--INT-22d3ee?style=for-the-badge" alt="Multi-INT"></a>
<a href="#"><img src="https://img.shields.io/badge/Licencia-MIT_uso_restringido-eab308?style=for-the-badge" alt="License"></a>

<br>
<br>

### 👁 **ATALAYA — Plataforma de Inteligencia Multi-INT con IA Soberana**

**Centro de Mando y Control de Inteligencia · Versión 2.0**

<br>

<sub>OSINT · SOCMINT · GEOINT · IMINT · FININT · CYBINT · DARKWEB · FUSION ENGINE</sub>

<br>

[**🚀 Despliegue**](#-despliegue-operativo) ·
[**🏗 Arquitectura**](#-arquitectura-de-la-plataforma) ·
[**📋 Documentación**](#-documentación-operativa) ·
[**📊 Compliance**](#-cumplimiento-estatal) ·
[**🛠 Capacidades**](#-capacidades-multi-int)

</div>

---

> [!CAUTION]
> **DOCUMENTACIÓN CLASIFICADA — USO RESTRINGIDO.**
> El acceso a esta plataforma requiere niveles de autorización adecuados. Toda actividad es registrada en una **cadena de custodia inmutable mediante hash chaining (SHA-256)** y firmada criptográficamente. La distribución, posesión o uso fuera del marco autorizado constituye delito penal conforme al Código Penal arts. 197-264 y normativa internacional aplicable.

---

## 🎖 Visión Estratégica

<table>
<tr>
<td width="35%" align="center">
<img src="docs/images/atalaya-logo.svg" alt="Atalaya Logo" width="260">
</td>
<td width="65%" valign="top">

**ATALAYA** ha evolucionado de una herramienta de recolección OSINT a una **plataforma de Inteligencia de Grado Estatal**. Diseñada para analistas de inteligencia, operativos de ciberseguridad y unidades de defensa, Atalaya v2.0 proporciona una **visión holística de amenazas** mediante la fusión de múltiples disciplinas de inteligencia en tiempo real.

**¿Qué resuelve?**
- Recolectar, fusionar y correlacionar 8 disciplinas INT bajo un único motor
- Operar con **soberanía total** mediante LLM local (Ollama / Qwen / Llama)
- Generar inteligencia auditada con **cadena de custodia inmutable**
- Exportar conforme estándares STIX 2.1 + STANAG 4774/4778
- Desplegar en modo air-gap conforme ENS Alta + NATO INFOSEC

</td>
</tr>
</table>

---

## 📊 Capacidades Multi-INT

Atalaya integra **8 disciplinas** bajo un único motor de fusión correlacional:

<table>
<thead>
<tr><th>Disciplina</th><th>Capacidad</th><th>Clearance</th><th>Estado</th></tr>
</thead>
<tbody>
<tr><td>🌐 <b>OSINT</b></td><td>DNS, IP, dominios, infraestructura, WHOIS</td><td>UNCLASSIFIED–RESTRICTED</td><td>✅ OPERATIVO</td></tr>
<tr><td>👥 <b>SOCMINT</b></td><td>Grafos de influencia, perfiles, redes sociales</td><td>RESTRICTED</td><td>✅ OPERATIVO</td></tr>
<tr><td>🛰 <b>GEOINT</b></td><td>Análisis satelital, mapas tácticos dinámicos</td><td>CONFIDENTIAL</td><td>✅ OPERATIVO</td></tr>
<tr><td>📷 <b>IMINT</b></td><td>EXIF profundo, OCR, análisis de manipulación</td><td>CONFIDENTIAL</td><td>✅ OPERATIVO</td></tr>
<tr><td>💰 <b>FININT</b></td><td>Rastreo cripto-activos, detección AML</td><td>CONFIDENTIAL</td><td>✅ OPERATIVO</td></tr>
<tr><td>🛡 <b>CYBINT</b></td><td>MITRE ATT&CK mapping, IoCs, threat intel</td><td>CONFIDENTIAL</td><td>✅ OPERATIVO</td></tr>
<tr><td>🕳 <b>DARKWEB</b></td><td>Breach databases, paste sites, mercados</td><td>SECRET</td><td>✅ OPERATIVO</td></tr>
<tr><td>🧠 <b>FUSION</b></td><td>Correlación cruzada de todas las disciplinas</td><td>Variable</td><td>✅ OPERATIVO</td></tr>
</tbody>
</table>

---

## 🏗 Arquitectura de la Plataforma

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/atalaya-stack.svg">
  <img src="docs/images/atalaya-stack.svg" alt="Atalaya Multi-INT Fusion Stack" width="95%">
</picture>
</div>

<details>
<summary><b>📐 Motor de Fusión Inteligente (mermaid)</b></summary>

```mermaid
graph LR
    A[OSINT] --> Fusion
    B[IMINT] --> Fusion
    C[FININT] --> Fusion
    D[DARKWEB] --> Fusion
    E[CYBINT] --> Fusion
    SOC[SOCMINT] --> Fusion
    GEO[GEOINT] --> Fusion
    Fusion[Multi-INT Fusion Engine] --> G[Evaluación de Amenazas]
    Fusion --> H[Perfil de Objetivo]
    Fusion --> I[STIX 2.1 Bundle]
    Fusion --> J[BDA + STANAG 4778]
    style Fusion fill:#1a1a1a,stroke:#22d3ee,stroke-width:3px,color:#fff
```

</details>

<details>
<summary><b>🔗 Cadena de Custodia e Integridad (Hash Chain)</b></summary>

```mermaid
sequenceDiagram
    autonumber
    participant Op as Operador
    participant Sys as Atalaya Core
    participant LLM as LLM Router (Gating)
    participant DB as Audit Chain
    participant Sign as Signing Officer

    Note over Op,Sign: Flujo de Integridad de Grado Forense

    Op->>Sys: Acción (búsqueda / extracción / análisis)
    Sys->>LLM: Verifica classification gating
    LLM-->>Sys: Eligible providers (local-only si >= CONFIDENTIAL)
    Sys->>Sys: Genera hash SHA-256 del evento
    Sys->>DB: Registra evento + prev_hash
    DB-->>Sys: ACK con row_hash
    Op->>Sign: Solicita firma STANAG 4778
    Sign-->>Op: Reporte firmado Ed25519
    Sys-->>Op: Resultado con ID de custodia inmutable
```

</details>

---

## 🛡 Seguridad y Gobernanza

Implementación de protocolos de seguridad militar para la protección de activos de inteligencia:

| Capacidad | Implementación |
|-----------|---------------|
| **LLM Classification Gating** | Tareas ≥ CONFIDENTIAL solo Ollama local · OpenAI/Anthropic/OpenRouter `forbidden_for_classified` · fail-closed |
| **Hash-Chain Audit** | SHA-256 chain en `core/audit.py` · WORM trigger Postgres roadmap · verify endpoint |
| **Clasificación 6 niveles** | UNCLASSIFIED · CUI · RESTRICTED · CONFIDENTIAL · SECRET · TOP_SECRET (STANAG 4774) |
| **MFA TOTP real** | Enrollment + ticket flow + JTI blacklist Redis · backup codes |
| **Anti-Brute Force** | Lockout progresivo a nivel de cuenta + IP |
| **WAF integrado** | CSP estricta · HSTS · Permissions-Policy · X-Frame-Options DENY |
| **STIX/TAXII 2.1** | Export endpoint `/api/v1/intel/stix/export` |
| **WebSocket Real-Time** | Alertas de amenazas + actualización de jobs en vivo |
| **Docker hardening** | `no-new-privileges` · networks segregadas · resource limits · read-only fs |

---

## 🚀 Despliegue Operativo

### Inicio rápido (entorno controlado)

```bash
# Clonar repositorio
git clone https://github.com/murdok1982/Atalaya-OSINT-AI-Platform
cd Atalaya-OSINT-AI-Platform

# Preparar entorno (genera secrets fuertes con openssl rand -hex 32)
cp .env.example .env
make generate-keys
nano .env   # rellenar POSTGRES_PASSWORD, REDIS_PASSWORD, NEO4J_PASSWORD, SECRET_KEY

# Lanzar Stack Completo
make docker-full
```

> ⚠️ **State-grade mode**: `docker-compose.yml` rechaza arrancar si los passwords críticos no están en `.env`. Esto es intencional — no hay defaults explotables.

### Servicios disponibles

| Servicio | URL | Descripción |
|----------|-----|-------------|
| **Command Center** | http://localhost:3000 | Frontend Next.js operacional |
| **Intelligence API** | http://localhost:8000/docs | OpenAPI/Swagger backend |
| **Observability** | http://localhost:3001 | Grafana dashboards |
| **Traffic Monitor** | http://localhost:9091 | Prometheus métricas |

---

## 📚 Documentación Operativa

| Documento | Audiencia |
|-----------|-----------|
| 📐 [Arquitectura del Stack](docs/images/atalaya-stack.svg) | Arquitectos, auditores |
| 🏷 [STANAG 4774 + 4778](compliance/STANAG_4774_4778.md) | Signing officers, compliance |
| 📊 [Dashboard Compliance](compliance/consolidated_compliance_dashboard.md) | Compliance officers |
| 🇪🇸 [ENS Alta — Matriz](compliance/ENS_ALTA_matrix.md) | Auditores ENS |
| 📋 [SOPs Operativos (7)](docs/SOPs/) | Operadores, IR Leads |
| ⚙ [Makefile](Makefile) | DevOps |

---

## 📊 Cumplimiento Estatal

<table>
<thead>
<tr><th align="left">Framework</th><th align="right">Score</th></tr>
</thead>
<tbody>
<tr><td><b>ENS Alta</b> (España RD 311/2022)</td><td align="right"><b>79%</b></td></tr>
<tr><td><b>STANAG 4774</b> (NATO Labels)</td><td align="right"><b>75%</b></td></tr>
<tr><td><b>STANAG 4778</b> (Metadata Binding)</td><td align="right"><b>63%</b></td></tr>
<tr><td><b>NIST SP 800-171 Rev.3</b></td><td align="right"><b>72%</b></td></tr>
<tr><td><b>NIST SP 800-172</b> (APT)</td><td align="right"><b>40%</b></td></tr>
<tr><td><b>DISA STIG</b> (subset)</td><td align="right"><b>91%</b></td></tr>
<tr><td><b>ISO/IEC 27001:2022</b></td><td align="right"><b>80%</b></td></tr>
<tr><td><b>NATO AC/35-D/1015</b> (INFOSEC)</td><td align="right"><b>77%</b></td></tr>
</tbody>
</table>

Detalle por control en [compliance/consolidated_compliance_dashboard.md](compliance/consolidated_compliance_dashboard.md).

---

## 🛠 Observabilidad y Métricas

Atalaya monitoriza cada operación mediante un stack completo de observabilidad:

- **Métricas de API**: latencia, tasa de errores, rendimiento de endpoints
- **Estado del Worker**: tasa de éxito de jobs, tiempos de procesamiento INT
- **Seguridad**: intentos de login fallidos, bloqueos de IP en tiempo real
- **LLM**: tokens consumidos, latencia por provider, classification distribution
- **Audit**: estado de cadena hash, eventos por hora, anomalías

---

## 🧪 Tests

```bash
cd backend
pytest tests/ -v

# Pruebas críticas:
# - test_llm_classification_gate.py — gating del LLM router
# - test_classification_unified.py — enum 6-nivel + helpers
# - test_chain_of_custody.py — hash chain integridad
# - test_security.py — auth + MFA + rate-limit
# - test_bruteforce.py — lockout progresivo
# - test_intelligence.py — endpoints intel
# - test_api.py — smoke test API
```

---

## 📞 Soporte

| | |
|---|---|
| **📧 Contacto técnico** | gustavolobatoclara@gmail.com |
| **🐛 Issues** | [GitHub Issues](https://github.com/murdok1982/Atalaya-OSINT-AI-Platform/issues) |
| **🔐 Vulnerabilidades** | GPG-cifrado · asunto `[SECURITY] [ATALAYA]` |

---

## 📜 Licencia

**MIT** con cláusula de uso restringido — software destinado exclusivamente a uso por personal autorizado en operaciones legítimas debidamente sancionadas por autoridad competente.

---

<div align="center">

<br>

<img src="docs/images/atalaya-logo.svg" alt="Atalaya Mark" width="80">

<br>
<br>

```
╔═══════════════════════════════════════════════════════════════════════╗
║                                                                       ║
║     « VIGILANCIA · INTELIGENCIA · INTEGRIDAD »                        ║
║                                                                       ║
║                    ATALAYA OSINT AI PLATFORM                          ║
║                                                                       ║
║           Centro de Mando y Control · Multi-INT · 2026                ║
║                                                                       ║
╚═══════════════════════════════════════════════════════════════════════╝
```

<sub>Built with FastAPI · Next.js 14 · PostgreSQL 16 · Qdrant · Neo4j · Kafka · Ollama · ARQ · STIX 2.1</sub>

</div>

---

## 💰 Apoya Este Proyecto

<div align="center">

### ¡Donaciones en Bitcoin Bienvenidas!

[![Bitcoin](https://img.shields.io/badge/Bitcoin-000000?style=for-the-badge&logo=bitcoin&logoColor=white)](https://bitcoin.org)

```
┌──────────────────────────────────────────────────┐
│             ₿ BTC Donation Address ₿              │
├──────────────────────────────────────────────────┤
│                                                  │
│  bc1qqphwht25vjzlptwzjyjt3sex7e3p8twn390fkw     │
│                                                  │
│  Network: Bitcoin (BTC)                          │
│                                                  │
│  Escanea el QR desde tu wallet:                  │
└──────────────────────────────────────────────────┘
```

![Bitcoin QR](https://api.qrserver.com/v1/create-qr-code/?size=250x250&data=bitcoin:bc1qqphwht25vjzlptwzjyjt3sex7e3p8twn390fkw)

**Direccion:** `bc1qqphwht25vjzlptwzjyjt3sex7e3p8twn390fkw`

*Apoya el desarrollo de herramientas de ciberseguridad open-source!* 🙏

</div>

---

## Support / Apoya este proyecto

I build open-source projects focused on applied AI, automation, and data intelligence.
Over on my GitHub you'll find things like AI-powered analysis engines, OSINT platforms for open-source research, Windows automation tools, and experiments with language models.
Everything is public and free, so anyone can use it, study it, or build on top of it. github.com/murdok1982

Keeping these projects alive takes a lot of hours. If any of them have helped you out or you just like what I'm doing, you can support me with a coffee: ko-fi.com/murdok1982

Every contribution goes straight back into shipping more open-source code.
