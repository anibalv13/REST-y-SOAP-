# Unidad 3 — SOA con Flask y PostgreSQL

Microservicios REST (Flask + Flask-RESTful) y SOAP (Spyne) con PostgreSQL, en una arquitectura modular.

## Estructura

```
Unidad-3/
├─ app/
│  ├─ __init__.py           # App factory, JSON provider, rutas
│  ├─ config.py             # Carga de .env y configuración de DB
│  ├─ db.py                 # Pool de conexiones y servicio DB
│  ├─ soap.py               # Servicio SOAP (Spyne) expuesto en /soap
│  └─ resources/
│     ├─ clientes.py        # Recurso Clientes
│     ├─ students.py        # Recurso Students
│     ├─ interacciones.py   # Recurso Interacciones
│     └─ health.py          # Recurso Health
├─ unidad3.py               # Punto de entrada (arranca la app)
├─ requirements.txt         # Dependencias
├─ .env                     # Variables de entorno (no subir a git)
└─ .env.example             # Ejemplo de configuración
```

## Requisitos
- Python 3.10+
- PostgreSQL accesible

## Instalación y configuración
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r .\requirements.txt
```
Crear `.env` (o copiar de `.env.example`) y ajustar credenciales:
```
DB_HOST=localhost
DB_NAME=uptamca_db
DB_USER=admin
DB_PASSWORD=admin
DB_PORT=5432
```

## Ejecutar (desarrollo)
```powershell
python .\unidad3.py
```
REST: http://localhost:5000
SOAP: http://localhost:5000/soap (WSDL: /soap?wsdl)

### Endpoints REST
- GET/POST /api/clientes
- GET/POST /api/students
- GET/POST /api/interacciones
- GET /api/health

### Documentación Swagger (Flasgger)
- UI: http://localhost:5000/apidocs/
- Especificación JSON: http://localhost:5000/apispec_1.json

Los endpoints están documentados usando docstrings en formato YAML dentro de cada método del recurso (Flasgger). Ejemplo abreviado:

```python
class Clientes(Resource):
		def get(self, cliente_id=None):
				"""
				Obtener clientes
				---
				tags: [Clientes]
				responses:
					200:
						description: OK
				"""
				# lógica
```

### Clientes de ejemplo
Ejecutar en otra terminal con el venv activo:
```powershell
python .\clients\rest_client.py   # Crea y lista clientes vía REST
python .\clients\soap_client.py   # Lista y consulta cliente vía SOAP
```

### Postman
- Colección: `postman/Unidad3.postman_collection.json`
- Importar: File → Import → Upload Files → seleccionar el JSON

## Documentación interna del código
- Se añadieron docstrings a todos los módulos, clases y métodos principales en `app/` y `clients/` para describir responsabilidades, entradas y salidas.
- Los recursos REST están documentados con secciones YAML compatibles con Flasgger dentro de cada método (GET/POST).
- La serialización de fechas y la configuración de Swagger están explicadas en `app/__init__.py`.

## Producción (opcional)
Servir REST+SOAP con Waitress y `unidad3:app` (usa DispatcherMiddleware):
```powershell
pip install waitress
waitress-serve --listen=0.0.0.0:5000 unidad3:app
```

## Notas
- Serialización de fechas: JSON provider y representaciones Flask-RESTful convierten datetime/date a ISO 8601.
- Pool de conexiones: inicialización perezosa con `.env` al primer uso.
- Seguridad: no subas `.env`.

## Problemas comunes
- `psycopg2.OperationalError` (autenticación): verifica credenciales y existencia de la DB `uptamca_db`.
- JSON no serializable: ya mitigado; para tipos no estándar, conviértelos a string/dict.
