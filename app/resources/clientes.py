"""Recursos REST para gestionar clientes.

Este módulo define el recurso Flask-RESTful `Clientes`, el cual expone:
- GET /api/clientes: lista todos los clientes.
- GET /api/clientes/<id>: obtiene un cliente específico.
- POST /api/clientes: crea un nuevo cliente.

Las respuestas y parámetros están documentados con Flasgger en los docstrings
de cada método.
"""

from flask_restful import Resource
from datetime import datetime
from ..db import get_db


class Clientes(Resource):
        """Recurso REST para operaciones CRUD básicas de clientes.

        Métodos:
        - get(cliente_id): lista todos o devuelve un cliente por id.
        - post(): crea un cliente con nombre y fecha de registro actual.
        """
        def get(self, cliente_id=None):
                """
                Obtener clientes
                ---
                tags:
                    - Clientes
                summary: Lista de clientes o uno por id
                description: |
                    - Sin `cliente_id`: devuelve la lista completa de clientes.
                    - Con `cliente_id`: devuelve el cliente correspondiente o 404 si no existe.
                responses:
                    200:
                        description: Operación exitosa
                        schema:
                            type: array
                            items:
                                $ref: '#/definitions/Cliente'
                    404:
                        description: No encontrado
                        schema:
                            type: object
                            properties:
                                error:
                                    type: string
                """
                db = get_db()
                if cliente_id:
                        cliente = db.execute(
                                "SELECT * FROM clientes WHERE id=%s",
                                (cliente_id,),
                                fetchone=True,
                        )
                        if cliente:
                                return cliente
                        return {"error": "No encontrado"}, 404
                else:
                        return db.execute("SELECT * FROM clientes ORDER BY id", fetch=True)

        def post(self):
                """
                Crear cliente
                ---
                tags:
                    - Clientes
                summary: Crea un nuevo cliente
                parameters:
                    - in: body
                      name: body
                      required: true
                      schema:
                        type: object
                        required: [nombre]
                        properties:
                          nombre:
                            type: string
                responses:
                    200:
                        description: Cliente creado
                        schema:
                            type: object
                            properties:
                                msg: { type: string }
                                id: { type: integer }
                """
                db = get_db()
                data = getattr(__import__('flask').request, 'get_json')()
                new_id = db.execute(
                        "INSERT INTO clientes (nombre, fecha_registro) VALUES (%s, %s) RETURNING id",
                        (data["nombre"], datetime.now()),
                        fetchone=True,
                )
                return {"msg": "Cliente creado", "id": new_id["id"]}
