"""Recurso REST de estudiantes.

Expone endpoints para consultar y crear estudiantes:
- GET /api/students: lista todos los estudiantes.
- GET /api/students/<id>: devuelve un estudiante por id o 404.
- POST /api/students: crea un nuevo estudiante.
"""

from flask_restful import Resource
from ..db import get_db


class Students(Resource):
        """Recurso REST para estudiantes."""
        def get(self, student_id=None):
                """
                Obtener estudiantes
                ---
                tags:
                    - Students
                summary: Lista de estudiantes o uno por id
                responses:
                    200:
                        description: Operación exitosa
                        schema:
                            type: array
                            items:
                                $ref: '#/definitions/Student'
                    404:
                        description: No encontrado
                        schema:
                            type: object
                            properties:
                                error:
                                    type: string
                """
                db = get_db()
                if student_id:
                        student = db.execute(
                                "SELECT * FROM students WHERE id=%s",
                                (student_id,),
                                fetchone=True,
                        )
                        if student:
                                return student
                        return {"error": "No encontrado"}, 404
                else:
                        return db.execute("SELECT * FROM students ORDER BY id", fetch=True)

        def post(self):
                """
                Crear estudiante
                ---
                tags:
                    - Students
                summary: Crea un nuevo estudiante
                parameters:
                    - in: body
                      name: body
                      required: true
                      schema:
                        type: object
                                                                                                required: [name, last_name, date_birth, status]
                        properties:
                          name: { type: string }
                          last_name: { type: string }
                          date_birth: { type: string, format: date }
                                                                                                        status:
                                                                                                                type: integer
                                                                                                                enum: [0, 1]
                                                                                                                description: "0 = inactivo, 1 = activo. También se aceptan booleanos (true/false)."
                responses:
                    200:
                        description: Estudiante creado
                        schema:
                            type: object
                            properties:
                                msg: { type: string }
                                id: { type: integer }
                """
                db = get_db()
                data = getattr(__import__('flask').request, 'get_json')()
                # Convertir el estado booleano del payload a entero (0/1) para la DB
                raw_status = data.get("status")
                status_db: int
                if isinstance(raw_status, bool):
                        status_db = int(raw_status)
                elif isinstance(raw_status, int):
                        status_db = 1 if raw_status != 0 else 0
                elif isinstance(raw_status, str):
                        val = raw_status.strip().lower()
                        if val in ("true", "1", "yes", "si", "sí"):
                                status_db = 1
                        elif val in ("false", "0", "no"):
                                status_db = 0
                        else:
                                return {"error": "Campo 'status' inválido. Use booleano true/false."}, 400
                else:
                        return {"error": "Campo 'status' inválido. Use booleano true/false."}, 400

                new_id = db.execute(
                        "INSERT INTO students (name,last_name,date_birth,status) VALUES (%s,%s,%s,%s) RETURNING id",
                        (data["name"], data["last_name"], data["date_birth"], status_db),
                        fetchone=True,
                )
                return {"msg": "Student creado", "id": new_id["id"]}
