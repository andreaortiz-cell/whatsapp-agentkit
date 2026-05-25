# Dockerfile — Imagen Docker para producción
# Generado por AgentKit para G8 Soluciones

FROM python:3.12-slim

WORKDIR /app

# Copiar dependencias primero (cache de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . .

# Puerto del servidor
EXPOSE 8000

# Comando de inicio
CMD ["uvicorn", "agent.main:app", "--host", "0.0.0.0", "--port", "8000"]
