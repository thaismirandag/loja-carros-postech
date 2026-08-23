from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.use_cases.buscar_veiculo import BuscarVeiculoUseCase
from app.application.use_cases.cadastrar_veiculo import CadastrarVeiculoUseCase
from app.application.use_cases.editar_veiculo import EditarVeiculoUseCase
from app.application.use_cases.efetuar_venda import EfetuarVendaUseCase
from app.application.use_cases.listar_veiculos_a_venda import (
    ListarVeiculosAVendaUseCase,
)
from app.application.use_cases.listar_veiculos_vendidos import (
    ListarVeiculosVendidosUseCase,
)
from app.application.use_cases.processar_webhook_pagamento import (
    ProcessarWebhookPagamentoUseCase,
)
from app.infrastructure.database.session import get_db_session
from app.infrastructure.repositories.sqlalchemy_veiculo_repository import (
    SQLAlchemyVeiculoRepository,
)
from app.infrastructure.repositories.sqlalchemy_venda_repository import (
    SQLAlchemyVendaRepository,
)


def get_cadastrar_veiculo_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> CadastrarVeiculoUseCase:
    return CadastrarVeiculoUseCase(SQLAlchemyVeiculoRepository(session))


def get_editar_veiculo_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> EditarVeiculoUseCase:
    return EditarVeiculoUseCase(SQLAlchemyVeiculoRepository(session))


def get_buscar_veiculo_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> BuscarVeiculoUseCase:
    return BuscarVeiculoUseCase(SQLAlchemyVeiculoRepository(session))


def get_listar_a_venda_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> ListarVeiculosAVendaUseCase:
    return ListarVeiculosAVendaUseCase(SQLAlchemyVeiculoRepository(session))


def get_listar_vendidos_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> ListarVeiculosVendidosUseCase:
    return ListarVeiculosVendidosUseCase(SQLAlchemyVeiculoRepository(session))


def get_efetuar_venda_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> EfetuarVendaUseCase:
    return EfetuarVendaUseCase(
        SQLAlchemyVeiculoRepository(session),
        SQLAlchemyVendaRepository(session),
    )


def get_processar_webhook_use_case(
    session: AsyncSession = Depends(get_db_session),
) -> ProcessarWebhookPagamentoUseCase:
    return ProcessarWebhookPagamentoUseCase(
        SQLAlchemyVeiculoRepository(session),
        SQLAlchemyVendaRepository(session),
    )
