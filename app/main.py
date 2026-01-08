from fastapi import FastAPI
from app.clientes.router import router as clientes_router

app = FastAPI(
    title="Proxy Clientes Seguros",
    version="1.0.0"
)

app.include_router(clientes_router)
