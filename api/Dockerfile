FROM python:3.12-alpine

WORKDIR /app

# Instalar dependencias
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fuente de la API
COPY src/ .

# Exponer puerto interno 5000
EXPOSE 5000

CMD ["python", "app.py"]
