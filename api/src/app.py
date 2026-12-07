import os
from flask import Flask, jsonify

app = Flask(__name__)

# Catálogo simulado de documentos
DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de Procedimientos Administrativos", "categoria": "Normativa", "version": "1.2"},
    {"id": 2, "titulo": "Protocolo de Atención al Usuario", "categoria": "Operaciones", "version": "2.0"},
    {"id": 3, "titulo": "Reglamento Interno de Seguridad", "categoria": "Seguridad", "version": "1.0"}
]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "servicio": os.getenv("APP_NAME", "api-documentos"),
        "entorno": os.getenv("APP_ENV", "local")
    }), 200

@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    return jsonify({
        "total": len(DOCUMENTOS),
        "documentos": DOCUMENTOS
    }), 200

if __name__ == "__main__":
    puerto = int(os.getenv("API_PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
