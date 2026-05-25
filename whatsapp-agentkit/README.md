# 🤖 WhatsApp Agent Kit — G8 Soluciones

Agente de WhatsApp con IA para G8 Soluciones. Responde consultas de clientes automáticamente usando Claude AI (Anthropic), con memoria de conversaciones y soporte para Twilio y Meta Cloud API.

---

## 📋 Requisitos previos

- Python 3.10 o superior
- Una cuenta en [Twilio](https://twilio.com) (gratis para sandbox)
- Una API Key de [Anthropic](https://console.anthropic.com)
- [ngrok](https://ngrok.com/download) instalado para desarrollo local

---

## ⚡ Instalación rápida

### 1. Descargar el proyecto

Descarga y descomprime el ZIP, luego abre una terminal en la carpeta:

```bash
cd whatsapp-agentkit
```

### 2. Instalar dependencias

```bash
pip install fastapi uvicorn anthropic httpx python-dotenv sqlalchemy pyyaml aiosqlite python-multipart
```

> En Windows usa `pip` directamente. En Mac/Linux puede ser necesario `pip3`.

### 3. Configurar variables de entorno

Abre el archivo `.env` con cualquier editor de texto:

```bash
# Windows
notepad .env

# Mac / Linux
nano .env
```

Completa los valores:

```env
# Anthropic (REQUERIDO)
ANTHROPIC_API_KEY=sk-ant-TU_API_KEY_AQUI

# Proveedor de WhatsApp
WHATSAPP_PROVIDER=twilio

# Twilio
TWILIO_ACCOUNT_SID=AC7afe297a11fe74d2add0a310c87beb76
TWILIO_AUTH_TOKEN=TU_AUTH_TOKEN
TWILIO_PHONE_NUMBER=+14155238886

# Servidor
PORT=8000
ENVIRONMENT=development

# Base de datos (SQLite local por defecto)
DATABASE_URL=sqlite+aiosqlite:///./agentkit.db
```

> 🔑 Obtén tu Anthropic API Key en [console.anthropic.com](https://console.anthropic.com) → API Keys

---

## 🚀 Levantar el servidor

Necesitas **2 terminales abiertas al mismo tiempo**.

### Terminal 1 — Servidor del agente

```bash
# Windows
python -m uvicorn agent.main:app --reload --port 8000

# Mac / Linux
uvicorn agent.main:app --reload --port 8000
```

Deberías ver:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
🚀 Servidor AgentKit G8 Soluciones corriendo en puerto 8000
📱 Proveedor de WhatsApp: ProveedorTwilio
```

### Terminal 2 — Túnel público con ngrok

```bash
ngrok http 8000
```

Copia la URL que aparece en `Forwarding`, por ejemplo:
```
https://abc123.ngrok-free.app
```

---

## 📱 Conectar con WhatsApp (Twilio Sandbox)

### 1. Activar tu número en el sandbox

Desde tu WhatsApp personal, envía el mensaje al número de Twilio:

```
+1 415 523 8886
```

Con el código:
```
join shells-likely
```

### 2. Configurar el webhook en Twilio

1. Ve a [Twilio Console](https://console.twilio.com)
2. Navega a **Messaging → Try it out → Send a WhatsApp message → Sandbox settings**
3. En el campo **"When a message comes in"** pega:

```
https://TU-URL.ngrok-free.app/webhook
```

4. Método: **HTTP POST**
5. Click en **Save**

### 3. Probar

Envía un mensaje desde tu WhatsApp al número `+1 415 523 8886` y el agente G8 responderá automáticamente.

---

## 🧪 Probar sin WhatsApp (modo local)

Puedes simular conversaciones directamente en la terminal:

```bash
python tests/test_local.py
```

Comandos disponibles dentro del simulador:

| Comando | Descripción |
|---|---|
| `/salir` | Termina la sesión |
| `/limpiar` | Borra el historial de la conversación |
| `/historial` | Muestra los mensajes guardados |

---

## 📁 Estructura del proyecto

```
whatsapp-agentkit/
├── agent/
│   ├── main.py          # Servidor FastAPI + webhook
│   ├── brain.py         # Conexión con Claude AI
│   ├── memory.py        # Memoria de conversaciones (SQLite)
│   ├── tools.py         # Herramientas específicas de G8
│   └── providers/
│       ├── base.py      # Interfaz base
│       ├── meta.py      # Adaptador Meta Cloud API
│       └── twilio.py    # Adaptador Twilio
├── config/
│   ├── business.yaml    # Información del negocio
│   └── prompts.yaml     # System prompt del agente
├── tests/
│   └── test_local.py    # Simulador de chat local
├── .env                 # Variables de entorno (no subir a Git)
├── requirements.txt     # Dependencias Python
├── Dockerfile           # Imagen Docker para producción
└── docker-compose.yml   # Configuración Docker Compose
```

---

## 🌐 Endpoints disponibles

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/` | Health check — verifica que el servidor está activo |
| `GET` | `/webhook` | Verificación del webhook (Meta Cloud API) |
| `POST` | `/webhook` | Recibe mensajes entrantes de WhatsApp |

---

## ☁️ Despliegue en producción (Railway)

Para dejar el agente corriendo 24/7 sin depender de tu computadora:

### 1. Crear proyecto en Railway

1. Ve a [railway.app](https://railway.app) y crea una cuenta
2. Click en **New Project → Deploy from GitHub repo**
3. Conecta tu repositorio

### 2. Configurar variables de entorno en Railway

En el panel de Railway ve a **Variables** y agrega:

```
ANTHROPIC_API_KEY=sk-ant-...
WHATSAPP_PROVIDER=twilio
TWILIO_ACCOUNT_SID=AC...
TWILIO_AUTH_TOKEN=...
TWILIO_PHONE_NUMBER=+14155238886
ENVIRONMENT=production
DATABASE_URL=postgresql://...  (Railway provee una DB PostgreSQL)
```

### 3. Actualizar el webhook en Twilio

Railway te dará una URL fija como `https://tu-proyecto.up.railway.app`. Actualiza el webhook en Twilio con:

```
https://tu-proyecto.up.railway.app/webhook
```

> ✅ Con Railway ya no necesitas ngrok ni tener tu computadora encendida.

---

## 🐳 Docker (opcional)

```bash
# Construir imagen
docker build -t agentkit-g8 .

# Levantar con docker-compose
docker-compose up -d
```

---

## ⚠️ Notas importantes

- **No subas el archivo `.env` a GitHub** — contiene claves privadas. Está incluido en `.gitignore`.
- **La URL de ngrok cambia** cada vez que lo reinicias. Deberás actualizar el webhook en Twilio cada vez.
- **Para producción** usa Railway (o cualquier servidor) para tener una URL fija permanente.
- Las credenciales de Twilio deben mantenerse privadas. Si las expones accidentalmente, **rota el Auth Token** desde la consola de Twilio.

---

## 🆘 Solución de problemas comunes

**`'uvicorn' is not recognized`**
```bash
# Usa python -m uvicorn en Windows
python -m uvicorn agent.main:app --reload --port 8000
```

**`No module named 'agent.memory'`**
```bash
# Asegúrate de estar en la carpeta raíz del proyecto
cd whatsapp-agentkit
python -m uvicorn agent.main:app --reload --port 8000
```

**`ERROR: Could not open requirements.txt`**
```bash
# Estás en la carpeta incorrecta. Navega primero a la carpeta del proyecto
cd C:\Users\TU_USUARIO\Downloads\whatsapp-agentkit
```

**El agente no responde en WhatsApp**
1. Verifica que uvicorn esté corriendo en el puerto 8000
2. Verifica que ngrok esté activo y la URL esté actualizada en Twilio
3. Confirma que enviaste el mensaje `join shells-likely` al número de Twilio para activar el sandbox





