#!/usr/bin/env python3
# tests/test_local.py — Simulador de chat para probar el agente localmente
# Generado por AgentKit para G8 Soluciones

"""
Simula un chat de WhatsApp directamente en la terminal.
Te permite probar que el agente G8 responde correctamente
ANTES de conectarlo a WhatsApp real.

Uso:
    python tests/test_local.py

Comandos especiales dentro del chat:
    /salir    — Termina la sesión
    /limpiar  — Borra el historial de la conversación actual
    /historial — Muestra los mensajes guardados
"""

import asyncio
import sys
import os

# Agregar el directorio raíz al path para importar los módulos del agente
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

from agent.brain import generar_respuesta, cargar_system_prompt
from agent.memory import inicializar_db, guardar_mensaje, obtener_historial, limpiar_historial


TELEFONO_PRUEBA = "+59170000001"  # Número ficticio para la sesión de prueba


def imprimir_bienvenida():
    print("\n" + "="*60)
    print("  AgentKit — Test Local | G8 Soluciones")
    print("="*60)
    print("  Simula un chat de WhatsApp en la terminal")
    print("  Escribe como si fueras un cliente de G8")
    print()
    print("  Comandos: /salir | /limpiar | /historial")
    print("="*60 + "\n")


async def main():
    # Inicializar base de datos
    await inicializar_db()

    imprimir_bienvenida()

    print(f"💬 Iniciando conversación de prueba (número: {TELEFONO_PRUEBA})")
    print("  El agente tiene memoria — los mensajes se guardan entre sesiones\n")

    while True:
        try:
            # Leer input del usuario
            entrada = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Sesión terminada.")
            break

        if not entrada:
            continue

        # Comandos especiales
        if entrada.lower() == "/salir":
            print("\n👋 Hasta luego. ¡Vuelve cuando quieras probar más!")
            break

        elif entrada.lower() == "/limpiar":
            await limpiar_historial(TELEFONO_PRUEBA)
            print("🗑️  Historial de esta conversación borrado.\n")
            continue

        elif entrada.lower() == "/historial":
            historial = await obtener_historial(TELEFONO_PRUEBA)
            if not historial:
                print("📭 No hay mensajes guardados aún.\n")
            else:
                print(f"\n📜 Historial ({len(historial)} mensajes):")
                for msg in historial:
                    rol = "Tú" if msg["role"] == "user" else "G8"
                    print(f"  [{rol}]: {msg['content'][:80]}...")
                print()
            continue

        # Obtener historial y generar respuesta
        historial = await obtener_historial(TELEFONO_PRUEBA)

        print("G8: ⏳ Pensando...", end="\r")
        respuesta = await generar_respuesta(entrada, historial)

        # Guardar en memoria
        await guardar_mensaje(TELEFONO_PRUEBA, "user", entrada)
        await guardar_mensaje(TELEFONO_PRUEBA, "assistant", respuesta)

        # Mostrar respuesta
        print(f"G8: {respuesta}\n")


if __name__ == "__main__":
    asyncio.run(main())
