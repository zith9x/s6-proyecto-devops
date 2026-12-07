import sys
import os

ruta_actual = os.path.dirname(__file__)
sys.path.insert(0, os.path.abspath(os.path.join(ruta_actual, "../src")))
sys.path.insert(0, os.path.abspath(os.path.join(ruta_actual, "..")))

from app import app  


def test_health_endpoint():
    cliente = app.test_client()
    respuesta = cliente.get("/health")
    datos = respuesta.get_json()

    assert respuesta.status_code == 200
    assert datos["status"] == "ok"


def test_documentos_endpoint():
    cliente = app.test_client()
    respuesta = cliente.get("/api/documentos")
    datos = respuesta.get_json()

    assert respuesta.status_code == 200
    assert "documentos" in datos
    assert datos["total"] >= 1
    assert "categoria" in datos["documentos"][0]
