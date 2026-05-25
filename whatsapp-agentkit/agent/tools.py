# agent/tools.py — Herramientas específicas de G8 Soluciones
# Generado por AgentKit

"""
Herramientas específicas del negocio para el agente G8.
Incluye utilidades para: horario, cotización, calificación de leads y derivación.
"""

import yaml
import logging
from datetime import datetime

logger = logging.getLogger("agentkit")


def cargar_info_negocio() -> dict:
    """Carga la configuración del negocio desde config/business.yaml."""
    try:
        with open("config/business.yaml", "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except FileNotFoundError:
        logger.error("config/business.yaml no encontrado")
        return {}


def esta_en_horario() -> bool:
    """
    Verifica si actualmente estamos dentro del horario de atención de G8 Soluciones.
    Lunes-Viernes: 08:00-18:00
    Sábados: 08:00-12:00
    Domingos: Cerrado
    """
    ahora = datetime.now()
    dia_semana = ahora.weekday()  # 0=lunes, 6=domingo
    hora = ahora.hour + ahora.minute / 60

    if dia_semana < 5:  # Lunes a Viernes
        return 8.0 <= hora < 18.0
    elif dia_semana == 5:  # Sábado
        return 8.0 <= hora < 12.0
    else:  # Domingo
        return False


def obtener_horario_texto() -> str:
    """Retorna el horario de atención como texto legible."""
    return "Lunes a Viernes de 08:00 a 18:00 y Sábados de 08:00 a 12:00. También puedes cotizar en nuestra web 24/7."


def obtener_ubicacion() -> dict:
    """Retorna la información de ubicación de G8 Soluciones."""
    return {
        "direccion": "Barrio Conavi, Av. 4to anillo #3505, esquina Av. Guapay",
        "ciudad": "Santa Cruz de la Sierra, Bolivia",
        "google_maps": "https://maps.google.com/?q=Av.+4to+anillo+3505+Santa+Cruz+de+la+Sierra+Bolivia",
        "acceso_carga": True,
        "visita_sin_cita": True,
    }


def obtener_servicios_disponibles() -> list[str]:
    """Retorna la lista de servicios que ofrece G8 Soluciones."""
    return [
        "Redes y Telecomunicaciones (FTTH/HFC)",
        "Data Center",
        "Sala de Control y Video Wall",
        "Electricidad (media y baja tensión)",
        "Seguridad Electrónica (CCTV, control de acceso)",
        "Detección y Extinción de Incendios",
        "Automatización (BMS, SCADA)",
        "Audio y Megafonía",
    ]


def obtener_metodos_pago() -> list[str]:
    """Retorna los métodos de pago aceptados."""
    return ["Transferencia bancaria", "Efectivo", "QR", "Tarjeta de crédito"]


def clasificar_tipo_cliente(descripcion: str) -> str:
    """
    Clasifica el tipo de cliente según palabras clave en su descripción.

    Args:
        descripcion: Lo que el cliente describió de sí mismo o su proyecto

    Returns:
        Tipo de cliente: instalador | integrador | redistribuidor | cliente_final
    """
    descripcion_lower = descripcion.lower()

    if any(p in descripcion_lower for p in ["instalo", "instalador", "instalar", "técnico", "tecnico"]):
        return "instalador"
    elif any(p in descripcion_lower for p in ["integrador", "integro", "integración"]):
        return "integrador"
    elif any(p in descripcion_lower for p in ["reventa", "revendedor", "distribuyo", "distribuidor", "mayorista"]):
        return "redistribuidor"
    else:
        return "cliente_final"


def generar_resumen_cotizacion(datos: dict) -> str:
    """
    Genera un resumen de cotización para derivar al equipo de ventas.

    Args:
        datos: Dict con información recopilada del cliente

    Returns:
        Resumen formateado como texto
    """
    resumen = "📋 *Solicitud de cotización*\n\n"
    if datos.get("nombre"):
        resumen += f"👤 Cliente: {datos['nombre']}\n"
    if datos.get("tipo_cliente"):
        resumen += f"🏷️ Tipo: {datos['tipo_cliente']}\n"
    if datos.get("servicio"):
        resumen += f"🔧 Servicio: {datos['servicio']}\n"
    if datos.get("descripcion"):
        resumen += f"📝 Detalle: {datos['descripcion']}\n"
    if datos.get("ciudad"):
        resumen += f"📍 Ciudad: {datos['ciudad']}\n"
    if datos.get("contacto"):
        resumen += f"📞 Contacto: {datos['contacto']}\n"
    resumen += f"\n⏰ Recibido: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    return resumen
