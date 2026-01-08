from fastapi import APIRouter
from app.clientes.schemas import ClienteCreate, ClienteUpdate
from app.clientes.service import (
    crear_cliente,
    actualizar_cliente,
    listar_clientes,
    obtener_cliente
)

router = APIRouter(
    prefix="/api/clientes",
    tags=["Clientes"]
)


@router.post("/", status_code=201)
def crear(payload: ClienteCreate):
    return crear_cliente(payload.dict())


@router.get("/")
def listar(
    email: str | None = None,
    documento: str | None = None,
    estado_lead: str | None = None
):
    return listar_clientes(
        email=email,
        documento=documento,
        estado_lead=estado_lead
    )


@router.get("/{cliente_id}")
def obtener(cliente_id: int):
    return obtener_cliente(cliente_id)


@router.put("/{cliente_id}")
def actualizar(cliente_id: int, payload: ClienteUpdate):
    return actualizar_cliente(
        cliente_id,
        payload.dict(exclude_unset=True)
    )
