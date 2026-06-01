FROM python:3.11-alpine

WORKDIR /app

# Instalamos supervisor SI ES RPC es nativo, WEBSOCKETS NO
RUN apk add --no-cache supervisor && pip install --no-cache-dir websockets

# Copiamos todos los scripts y la configuración a la carpeta /app
COPY app/nodo_a.py app/nodo_b.py app/nodo_c.py supervisord.conf ./

# Exponemos el puerto del Nodo A para poder dispararle desde Windows
EXPOSE 3000

# Arrancamos supervisord usando nuestro archivo de configuración
CMD ["supervisord", "-c", "/app/supervisord.conf"]