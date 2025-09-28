"""Servicio SOAP (Spyne) para clientes.

Expone operaciones SOAP:
- GetCliente(cliente_id) -> Cliente
- ListClientes() -> Array[Cliente]

Montado bajo la ruta /soap mediante `unidad3.py`.
"""

from spyne import Application, rpc, ServiceBase, Integer, Unicode, DateTime, ComplexModel, Array, Fault
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication

from .db import get_db


class Cliente(ComplexModel):
    """Modelo SOAP que representa un cliente."""
    id = Integer
    nombre = Unicode
    fecha_registro = DateTime


class ClientesSoapService(ServiceBase):
    """Operaciones SOAP relacionadas con clientes."""
    @rpc(Integer, _returns=Cliente)
    def GetCliente(ctx, cliente_id):
        db = get_db()
        row = db.execute("SELECT * FROM clientes WHERE id=%s", (cliente_id,), fetchone=True)
        if not row:
            raise Fault(faultcode='Client', faultstring=f"Cliente id={cliente_id} no encontrado")
        return Cliente(id=row.get('id'), nombre=row.get('nombre'), fecha_registro=row.get('fecha_registro'))

    @rpc(_returns=Array(Cliente))
    def ListClientes(ctx):
        db = get_db()
        rows = db.execute("SELECT * FROM clientes ORDER BY id", fetch=True)
        return [Cliente(id=r.get('id'), nombre=r.get('nombre'), fecha_registro=r.get('fecha_registro')) for r in rows]


soap_app = Application(
    [ClientesSoapService],
    tns='urn:clientes',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

soap_wsgi_app = WsgiApplication(soap_app)
