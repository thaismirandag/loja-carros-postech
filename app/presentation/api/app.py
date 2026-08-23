from fastapi import FastAPI

from app.presentation.api.exception_handlers import register_exception_handlers
from app.presentation.api.routers.veiculos import router as veiculos_router
from app.presentation.api.routers.webhooks import router as webhooks_router

API_DESCRIPTION = """
API da plataforma de revenda de veículos.

## Fluxo de venda
1. Cadastre o veículo (`POST /veiculos`).
2. Efetue a venda (`POST /veiculos/{id}/venda`) — o veículo fica reservado e a API devolve codigo_pagamento.
3. O processador de pagamento chama o webhook:
   - pago: veículo vai para a listagem de vendidos;
   - cancelado: veículo volta para a listagem à venda.
"""


def create_app() -> FastAPI:
    app = FastAPI(
        title="API Loja de Carros",
        description=API_DESCRIPTION,
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json"
    )
    register_exception_handlers(app)
    app.include_router(veiculos_router)
    app.include_router(webhooks_router)

    @app.get("/health", tags=["Infra"], summary="Health check")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app
