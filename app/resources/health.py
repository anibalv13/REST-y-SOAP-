"""Recurso de verificación de salud (health check).

Provee un endpoint simple para comprobar el estado de la API y la conexión
con la base de datos.
"""

from flask_restful import Resource
from ..db import get_db

class Health(Resource):
    """Endpoint de salud que realiza una consulta trivial a la base de datos."""
    def get(self):
                """
                Health check
                ---
                tags:
                    - Health
                summary: Verifica el estado de la API y la BD
                responses:
                    200:
                                description: Estado de salud
                                schema:
                                    $ref: '#/definitions/Health'
                """
                try:
                        res = get_db().execute("SELECT NOW()", fetchone=True)
                        return {"status": "ok", "db_time": res['now']}
                except Exception as e:
                        return {"status": "error", "msg": str(e)}
