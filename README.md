# Catálogo Documental - Proyecto DevOps

Proyecto integrador DevOps para una plataforma web local de consulta de documentos administrativos, compuesta por un servicio Frontend (`nginx:alpine`) y una API (`Python Flask`) orquestados con Docker Compose y validados mediante GitHub Actions.

## Objetivo

Desarrollar e integrar una solución web multicontenedor reproducible en el computador personal, aplicando Infraestructura como Código, control de versiones con Git/GitHub y automatización de integración continua.

## Funcionalidades

- Visualización de un catálogo simulado de documentos administrativos.
- Filtrado dinámico de documentos por categoría.
- Consulta del estado operativo del servicio mediante el endpoint `/health`.
- Comunicación interna entre contenedores (`frontend` → `http://api:5000`) mediante red privada de Docker Compose.

## Requisitos

- Git
- Docker Desktop
- Docker Compose
- Navegador web

## Configuración del entorno

El archivo `.env.example` contiene un ejemplo de configuración de las variables utilizadas por la API (`APP_NAME`, `APP_ENV`, `API_PORT` y `API_SECRET_KEY`).
Para configurar el entorno local, copiar `.env.example` como `.env` antes de levantar los servicios.
El archivo `.env` está excluido en `.gitignore` y no debe publicarse en GitHub.

## Instalación y ejecución

1. Clonar el repositorio:
   `git clone https://github.com/zith9x/s6-proyecto-devops.git`
2. Ingresar a la carpeta del proyecto:
   `cd s6-proyecto-devops`
3. Crear el archivo de variables de entorno local:
   `cp .env.example .env`
4. Validar la configuración de Docker Compose:
   `docker compose config`
5. Construir e iniciar los servicios:
   `docker compose up -d --build`
6. Abrir la aplicación en el navegador:
   `http://localhost:8080`

## Verificación y pruebas

- Consultar el estado y healthchecks de los contenedores: `docker compose ps`
- Revisar los registros de funcionamiento: `docker compose logs`
- Ejecutar pruebas automatizadas de la API: `docker compose run --rm -v "${PWD}/api/tests:/app/tests" api pytest tests`
- Detener y limpiar el entorno: `docker compose down`

## Seguridad

- No se utilizan credenciales ni contraseñas reales en el repositorio.
- El archivo `.gitignore` excluye el archivo `.env` y archivos temporales de ejecución.
- El archivo `.env.example` contiene únicamente valores ficticios de referencia.
- La API opera exclusivamente en el puerto interno `5000` sin exposición directa al computador anfitrión.
- Los datos del catálogo son simulados y están destinados exclusivamente a pruebas locales.