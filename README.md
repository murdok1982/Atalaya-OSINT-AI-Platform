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
<a href=".github/workflows/ci.yml"><img src="https://img.shields.io/badge/CI/CD-GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions" alt="CI/CD"></a>
<a href="#"><img src="https://img.shields.io/badge/Observabilidad-Prometheus_·_Grafana-E6522C?style=for-the-badge&logo=prometheus" alt="Observabilidad"></a>
<a href="runbooks/slo-sla.md"><img src="https://img.shields.io/badge/SLO-99.9%25-00C853?style=for-the-badge" alt="SLO"></a>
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
| 🆘 [Runbooks de Incidentes](runbooks/) | Respuesta a emergencias |
| 💾 [Backup Script](scripts/backup_db.sh) | DB cifrado + S3 + rotación |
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

## 🆕 Novedades — Mejoras Operativas v2.1

<table>
<tr>
<td width="50%" valign="top">

### 🤖 CI/CD Automatizado
Cada pull request pasa por **8 controles automáticos**:
lint → type-check → tests → SAST → 
escaneo de secretos → auditoría de dependencias → build Docker.
Nada roto llega a producción.

</td>
<td width="50%" valign="top">

### 🔐 Gestión de Secretos
Todos los secretos se escanean en cada PR. 
**Ninguna clave, token o contraseña** puede colarse en el código.
Los defaults inseguros se rechazan al arrancar.

</td>
</tr>
<tr>
<td valign="top">

### 📊 Observabilidad Total
**Logs estructurados** con `correlation_id` para trazar cada petición.
**10 métricas Prometheus**: latencia, tasa de error, profundidad de cola,
jobs fallados, salud de DB y Redis.
**Endpoint `/metrics`** listo para Grafana.

</td>
<td valign="top">

### 🔔 Alertas en Tiempo Real
8 reglas de alerta que disparan cuando:
- La cola de trabajos se acumula (>100)
- Falla el encolado de trabajos
- Hay errores de autenticación masivos
- La DB o Redis caen
- La latencia supera los 2 segundos

</td>
</tr>
<tr>
<td valign="top">

### 🏭 Entornos Multi-entorno
Validación **fail-fast** al arrancar: si falta una variable 
obligatoria o contiene `CHANGE_ME`, el servidor **no se inicia**.
Paridad entre desarrollo, staging y producción.

</td>
<td valign="top">

### 💾 Backups y DR
Backup cifrado de PostgreSQL con GPG.
Subida automática a S3.
Rotación: 90 días de retención.
**RPO: 24h · RTO: 4h**.

</td>
</tr>
<tr>
<td valign="top">

### 📘 Runbooks de Incidentes
4 runbooks documentados:

| Incidente | MTTR |
|-----------|------|
| Auth comprometida | ≤ 1 h |
| Cola/Redis caída | ≤ 30 min |
| Degradación API | ≤ 1 h |
| Rollback | ≤ 20 min |

</td>
<td valign="top">

### 📈 SLO / SLA
| Métrica | Target |
|---------|--------|
| Disponibilidad API | ≥ 99.9% |
| p95 latencia | ≤ 500 ms |
| Éxito de jobs | ≥ 95% |
| MTTR P1 | ≤ 2 h |

</td>
</tr>
</table>

---

## 🚀 Instalación (para cualquier persona — sin conocimientos técnicos)

### ¿Qué necesitas?

Solo un ordenador con **Windows, Mac o Linux** y ganas de probar.

### Paso 1: Descargar el programa

```bash
# Pídele a un amigo técnico que te ayude con esto:
git clone https://github.com/murdok1982/Atalaya-OSINT-AI-Platform
cd Atalaya-OSINT-AI-Platform
```

> 💡 **Si no entiendes el comando**: solo necesitas descargar la carpeta
> desde GitHub. Busca el botón verde "Code" → "Download ZIP", 
> descomprime y abre la terminal en esa carpeta.

### Paso 2: Encender los motores

```bash
# Una sola línea que lo prepara TODO:
docker compose up -d
```

> ⏳ **Espera unos minutos** mientras se descargan las piezas.
> Cuando veas que los mensajes paran, ya está listo.

### Paso 3: Abrir la aplicación

1. Abre tu navegador (Chrome, Edge, Firefox)
2. Escribe en la barra de direcciones: **`http://localhost:3000`**
3. ¡Listo! Ya ves la pantalla de inicio de Atalaya 🎉

### ¿Y si algo sale mal?

| Problema | Solución |
|----------|----------|
| Sale "puerto ocupado" | Cierra otros programas y prueba otra vez |
| No carga la página | Espera 30 segundos y actualiza (F5) |
| Pantalla en blanco | Ejecuta `docker compose logs backend` y copia el resultado en un issue de GitHub |

> 🛟 **Si te pierdes**: abre un issue en https://github.com/murdok1982/Atalaya-OSINT-AI-Platform/issues
> y explica lo que pasó. Respondemos en español.

---

## ⚙️ Configuración Rápida

Solo tienes que tocar un archivo: **`.env`**

```bash
# 1. Crear el archivo de configuración
cp .env.example .env

# 2. Generar claves secretas seguras
make generate-keys

# 3. ¡A jugar! (el sistema te avisa si falta algo)
docker compose up -d
```

### Las 3 cosas más importantes que revisar:

| Variable | ¿Qué es? | ¿Cómo la consigo? |
|----------|----------|-------------------|
| `POSTGRES_PASSWORD` | Contraseña de la base de datos | Cualquier contraseña segura que inventes |
| `REDIS_PASSWORD` | Contraseña de la memoria rápida | Otra contraseña diferente |
| `SECRET_KEY` | Llave maestra de cifrado | `python scripts/generate_keys.py` (se genera sola) |

> 🚨 **Importante**: No dejes `CHANGE_ME` en ninguna variable.
> El sistema **no arrancará** si detecta valores por defecto.

---

## 🛠 Observabilidad y Métricas

Atalaya monitoriza cada operación mediante un stack completo de observabilidad:

| Componente | Lo que mide |
|------------|-------------|
| **📊 Prometheus** | 10+ métricas: latencia API p95, tasa error, profundidad cola, jobs fallados, salud DB/Redis, autenticaciones |
| **📈 Grafana** | Dashboards en `http://localhost:3001` con todo en tiempo real |
| **📝 Logs estructurados** | Cada petición tiene un `correlation_id` único para trazarla de principio a fin |
| **🧵 Trazas distribuidas** | OpenTelemetry: HTTP → ARQ job → worker → resultado |
| **🔔 Alertas** | 8 reglas que avisan si algo va mal (cola llena, DB caída, latencia alta) |
| **📘 Runbooks** | [Guías paso a paso](runbooks/) para resolver incidentes sin pánico |

Endpoint de métricas: `GET /metrics` (formato Prometheus)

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
