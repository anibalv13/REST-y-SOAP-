"""Cliente de ejemplo para consumir el servicio SOAP local.

Permite listar clientes y obtener un cliente por ID usando Zeep.
"""

from zeep import Client
from zeep.transports import Transport
from requests import Session

WSDL = "http://localhost:5000/soap?wsdl"


def list_clientes():
    """Invoca ListClientes() y muestra los resultados."""
    client = Client(WSDL, transport=Transport(session=Session()))
    items = client.service.ListClientes()
    print("ListClientes:")
    for c in items or []:
        print(f"  - id={c.id}, nombre={c.nombre}, fecha_registro={c.fecha_registro}")


def get_cliente(cid: int):
    """Invoca GetCliente(cid) y muestra el resultado o la Fault."""
    client = Client(WSDL, transport=Transport(session=Session()))
    try:
        c = client.service.GetCliente(cid)
        print(f"GetCliente({cid}): id={c.id}, nombre={c.nombre}, fecha_registro={c.fecha_registro}")
    except Exception as e:
        print("SOAP Fault:", e)


if __name__ == "__main__":
    list_clientes()
    get_cliente(1)
