from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.domain.exceptions import (
    CPFInvalidoError,
    DadosVeiculoInvalidosError,
    DomainError,
    PagamentoJaProcessadoError,
    VeiculoNaoDisponivelError,
    VeiculoNaoEditavelError,
    VeiculoNaoEncontradoError,
    VendaNaoEncontradaError,
)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(VeiculoNaoEncontradoError)
    @app.exception_handler(VendaNaoEncontradaError)
    async def not_found_handler(_request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(VeiculoNaoDisponivelError)
    @app.exception_handler(VeiculoNaoEditavelError)
    @app.exception_handler(PagamentoJaProcessadoError)
    async def conflict_handler(_request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=409, content={"detail": str(exc)})

    @app.exception_handler(DadosVeiculoInvalidosError)
    @app.exception_handler(CPFInvalidoError)
    async def unprocessable_handler(_request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=422, content={"detail": str(exc)})

    @app.exception_handler(DomainError)
    async def domain_error_handler(_request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})
