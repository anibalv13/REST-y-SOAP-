"""Cliente de ejemplo para consumir la API REST local.

Ejecutar directamente este script para probar el endpoint de salud,
crear un cliente y listar los clientes.
"""

import requests

BASE_URL = "http://localhost:5000"


def health():
    """Consulta el endpoint /api/health y muestra el resultado."""
    r = requests.get(f"{BASE_URL}/api/health")
    print("Health:", r.status_code, r.json())


def list_clientes():
    """Lista los clientes existentes vía REST."""
    r = requests.get(f"{BASE_URL}/api/clientes")
    print("Clientes:", r.status_code, r.json())


def create_cliente(nombre: str):
    """Crea un cliente con el nombre indicado.

    Args:
        nombre: Nombre del cliente a crear.
    """
    r = requests.post(f"{BASE_URL}/api/clientes", json={"nombre": nombre})
    print("Create cliente:", r.status_code, r.json())


if __name__ == "__main__":
    health()
    create_cliente("Cliente Demo")
    list_clientes()
