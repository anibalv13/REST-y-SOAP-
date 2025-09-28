"""Inicialización de la aplicación Flask.

Este módulo implementa el patrón app-factory `create_app`, configura un
proveedor JSON compatible con fechas ISO 8601, integra Flasgger para
documentación Swagger y registra los recursos REST.
"""

from flask import Flask
from flask_restful import Api
from flask.json.provider import DefaultJSONProvider
from datetime import datetime, date
import json
from flasgger import Swagger

from .config import load_env_config
from .resources.clientes import Clientes
from .resources.students import Students
from .resources.interacciones import Interacciones
from .resources.health import Health

class ISOJSONProvider(DefaultJSONProvider):
    """JSON provider que serializa datetime/date a ISO 8601 automáticamente."""
    def default(self, o):  # type: ignore[override]
        if isinstance(o, (datetime, date)):
            return o.isoformat()
        return super().default(o)

def _json_default(o):
    """Función auxiliar para `json.dumps` con soporte de fechas ISO 8601."""
    if isinstance(o, (datetime, date)):
        return o.isoformat()
    raise TypeError(f"Object of type {o.__class__.__name__} is not JSON serializable")


def create_app() -> Flask:
    """Crea y configura la instancia de la aplicación Flask.

    Retorna:
        Flask: Aplicación configurada con recursos REST y Swagger UI.
    """
    # Ensure env loaded and DB pool initialized by importing config/db modules
    load_env_config()

    app = Flask(__name__)
    app.json = ISOJSONProvider(app)

    api = Api(app)

    # Swagger (Flasgger) setup - Swagger 2.0 template
    swagger_template = {
        "swagger": "2.0",
        "info": {
            "title": "Unidad 3 API",
            "version": "1.0.0",
            "description": "API REST para clientes, estudiantes e interacciones."
        },
        "basePath": "/",
        "schemes": ["http"],
        "consumes": ["application/json"],
        "produces": ["application/json"],
        "definitions": {
            "Cliente": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "nombre": {"type": "string"},
                    "fecha_registro": {"type": "string", "format": "date-time"}
                }
            },
            "Student": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "name": {"type": "string"},
                    "last_name": {"type": "string"},
                    "date_birth": {"type": "string", "format": "date"},
                    "status": {
                        "type": "integer",
                        "enum": [0, 1],
                        "description": "Estado del estudiante: 0 = inactivo, 1 = activo. El endpoint acepta booleanos y los normaliza."
                    }
                }
            },
            "Interaccion": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "cliente_id": {"type": "integer"},
                    "pregunta": {"type": "string"},
                    "respuesta": {"type": "string"},
                    "fecha": {"type": "string", "format": "date-time"}
                }
            },
            "Health": {
                "type": "object",
                "properties": {
                    "status": {"type": "string"},
                    "db_time": {"type": "string", "format": "date-time"}
                }
            }
        }
    }
    Swagger(app, template=swagger_template, config={
        'headers': [],
        'specs': [
            {
                'endpoint': 'apispec_1',
                'route': '/apispec_1.json',
                'rule_filter': lambda rule: True,  # all in
                'model_filter': lambda tag: True,  # all in
            }
        ],
        'static_url_path': '/flasgger_static',
        'swagger_ui': True,
        'specs_route': '/apidocs/'
    })

    # Custom representation for Flask-RESTful
    def output_json(data, code, headers=None):
        """Serializa respuestas JSON con soporte de fechas ISO 8601.

        Esto asegura consistencia entre Flask-RESTful y el provider global.
        """
        dumped = json.dumps(data, default=_json_default, ensure_ascii=False)
        resp = app.make_response((dumped + "\n", code))
        if headers:
            resp.headers.extend(headers)
        return resp

    api.representations["application/json"] = output_json

    # Routes
    api.add_resource(Clientes, "/api/clientes", "/api/clientes/<int:cliente_id>")
    api.add_resource(Students, "/api/students", "/api/students/<int:student_id>")
    api.add_resource(Interacciones, "/api/interacciones", "/api/interacciones/cliente/<int:cliente_id>")
    api.add_resource(Health, "/api/health")

    return app
