"""Recurso REST para interacciones entre clientes y el sistema.

Permite listar interacciones globales o filtradas por cliente y crear nuevas
interacciones con marca de tiempo.
"""

from flask_restful import Resource
from datetime import datetime
from ..db import get_db


class Interacciones(Resource):
        """Recurso para consultar y crear interacciones."""
        def get(self, cliente_id=None):
                """
                Obtener interacciones
                ---
                tags:
                    - Interacciones
                summary: Lista de interacciones o filtradas por cliente
                responses:
                    200:
                        description: Operación exitosa
                        schema:
                            type: array
                            items:
                                $ref: '#/definitions/Interaccion'
                """
                db = get_db()
                if cliente_id:
                        return db.execute(
                                "SELECT * FROM interacciones WHERE cliente_id=%s ORDER BY fecha DESC",
                                (cliente_id,),
                                fetch=True,
                        )
                else:
                        return db.execute("SELECT * FROM interacciones ORDER BY fecha DESC", fetch=True)

        def post(self):
                """
                Crear interacción
                ---
                tags:
                    - Interacciones
                summary: Crea una nueva interacción
                parameters:
                    - in: body
                      name: body
                      required: true
                      schema:
                        type: object
                        required: [cliente_id, pregunta, respuesta]
                        properties:
                          cliente_id: { type: integer }
                          pregunta: { type: string }
                          respuesta: { type: string }
                responses:
                    200:
                        description: Interacción creada
                        schema:
                            type: object
                            properties:
                                msg: { type: string }
                                id: { type: integer }
                """
                db = get_db()
                data = getattr(__import__("flask").request, "get_json")()
                new_id = db.execute(
                        "INSERT INTO interacciones (cliente_id,pregunta,respuesta,fecha) VALUES (%s,%s,%s,%s) RETURNING id",
                        (data["cliente_id"], data["pregunta"], data["respuesta"], datetime.now()),
                        fetchone=True,
                )
                return {"msg": "Interacción creada", "id": new_id["id"]}
