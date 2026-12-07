FROM nginx:alpine

# Copiar interfaz HTML y configuración de proxy inverso
COPY frontend/src/index.html /usr/share/nginx/html/index.html
COPY config/nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
