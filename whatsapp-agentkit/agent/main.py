# agent/main.py — Servidor FastAPI + Webhook de WhatsApp
# Generado por AgentKit para G8 Soluciones

"""
Servidor principal del agente de WhatsApp de G8 Soluciones.
Funciona con cualquier proveedor (Meta, Twilio) gracias a la capa de providers.
"""

import os
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import PlainTextResponse
from dotenv import load_dotenv

from agent.brain import generar_respuesta
from agent.memory import inicializar_db, guardar_mensaje, obtener_historial
from agent.providers import obtener_proveedor

load_dotenv()

# Configuración de logging según entorno
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
log_level = logging.DEBUG if ENVIRONMENT == "development" else logging.INFO
logging.basicConfig(
    level=log_level,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("agentkit")

# Proveedor de WhatsApp (se configura en .env con WHATSAPP_PROVIDER)
proveedor = obtener_proveedor()
PORT = int(os.getenv("PORT", 8000))


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Inicializa la base de datos al arrancar el servidor."""
    await inicializar_db()
    logger.info("✅ Base de datos inicializada")
    logger.info(f"🚀 Servidor AgentKit G8 Soluciones corriendo en puerto {PORT}")
    logger.info(f"📱 Proveedor de WhatsApp: {proveedor.__class__.__name__}")
    yield
    logger.info("🛑 Servidor detenido")


app = FastAPI(
    title="AgentKit — G8 Soluciones WhatsApp Agent",
    description="Agente de WhatsApp con IA para G8 Soluciones",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def health_check():
    """Endpoint de salud para Railway y monitoreo."""
    return {
        "status": "ok",
        "service": "agentkit-g8-soluciones",
        "version": "1.0.0"
    }


@app.get("/webhook")
async def webhook_verificacion(request: Request):
    """
    Verificación GET del webhook.
    - Meta Cloud API: requiere responder el hub.challenge
    - Twilio: no usa este endpoint
    """
    resultado = await proveedor.validar_webhook(request)
    if resultado is not None:
        return PlainTextResponse(str(resultado))
    return {"status": "ok"}


@app.post("/webhook")
async def webhook_handler(request: Request):
    """
    Recibe mensajes de WhatsApp via el proveedor configurado.
    Procesa el mensaje → genera respuesta con Claude → envía de vuelta al cliente.
    """
    try:
        # Parsear webhook — el proveedor normaliza el formato
        mensajes = await proveedor.parsear_webhook(request)

        for msg in mensajes:
            # Ignorar mensajes propios o vacíos
            if msg.es_propio or not msg.texto:
                continue

            logger.info(f"📨 Mensaje entrante de {msg.telefono}: {msg.texto[:100]}")

            # Obtener historial previo de ese número de teléfono
            historial = await obtener_historial(msg.telefono)

            # Generar respuesta con Claude AI
            respuesta = await generar_respuesta(msg.texto, historial)

            # Guardar en memoria: mensaje del usuario + respuesta del agente
            await guardar_mensaje(msg.telefono, "user", msg.texto)
            await guardar_mensaje(msg.telefono, "assistant", respuesta)

            # Enviar respuesta por WhatsApp via el proveedor
            enviado = await proveedor.enviar_mensaje(msg.telefono, respuesta)

            if enviado:
                logger.info(f"✅ Respuesta enviada a {msg.telefono}")
            else:
                logger.warning(f"⚠️ No se pudo enviar a {msg.telefono} — revisar credenciales del proveedor")

        return {"status": "ok"}

    except Exception as e:
        logger.error(f"❌ Error en webhook: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
