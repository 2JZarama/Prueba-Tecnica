from app.ords.client import (
    get_clientes,
    get_cliente,
    create_cliente,
    update_cliente
)

from app.common.exceptions import conflict, not_found


def validar_duplicados(documento=None, email=None, exclude_id=None):
    params = {}

    if documento:
        params["documento_numero"] = documento

    if email:
        params["email"] = email

    if not params:
        return

    resultado = get_clientes(params)
    clientes = resultado.get("items", [])

    for c in clientes:
        if exclude_id and c.get("id") == exclude_id:
            continue
        conflict("Documento o email ya existen")


def crear_cliente(data: dict):
    validar_duplicados(
        documento=data.get("documento_numero"),
        email=data.get("email")
    )
    return create_cliente(data)


def actualizar_cliente(cliente_id: int, data: dict):
    cliente = get_cliente(cliente_id)

    if not cliente:
        not_found("Cliente no encontrado")

    validar_duplicados(
        documento=data.get("documento_numero"),
        email=data.get("email"),
        exclude_id=cliente_id
    )

    return update_cliente(cliente_id, data)


def listar_clientes(email=None, documento=None, estado_lead=None):
    params = {}

    if email:
        params["email"] = email
    if documento:
        params["documento_numero"] = documento
    if estado_lead:
        params["estado_lead"] = estado_lead

    return get_clientes(params)


def obtener_cliente(cliente_id: int):
    cliente = get_cliente(cliente_id)

    if not cliente:
        not_found("Cliente no encontrado")

    return cliente
