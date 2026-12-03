# 1. IMAGEN BASE: Usamos una version ligera y oficial de Python sobre Linux Alpine/Debian
FROM python:3.11-slim

# 2. DIRECTORIO DE TRABAJO: Carpeta interna dentro del contenedor donde vivira el proyecto
WORKDIR /app

# 3. VARIABLES DE ENTORNO: Evita que Python genere archivos .pyc y fuerza salida inmediata de logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. COPIAR MANIFIESTO DE DEPENDENCIAS: Aprovecha el sistema de cache de capas de Docker
COPY requirements.txt .

# 5. INSTALAR LIBRERIAS: Descarga Flask y Gunicorn dentro del contenedor sin guardar cache temporal
RUN pip install --no-cache-dir -r requirements.txt

# 6. COPIAR CODIGO FUENTE: Copia app.py y modelo_sensor.py al directorio /app
COPY . .

# 7. PUERTO DE RED: Documenta que el contenedor escuchara conexiones en el puerto 5000
EXPOSE 5000

# 8. COMANDO DE ENTRADA: Arranca Gunicorn enlazado a todas las interfaces de red (0.0.0.0)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:servidor_web"]