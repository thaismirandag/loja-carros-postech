from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.venda import Venda
from app.domain.repositories.venda_repository import VendaRepository
from app.infrastructure.database.mappers import (
    atualizar_venda_model,
    venda_to_entity,
    venda_to_model,
)
from app.infrastructure.database.models import VendaModel


class SQLAlchemyVendaRepository(VendaRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def salvar(self, venda: Venda) -> Venda:
        self._session.add(venda_to_model(venda))
        await self._session.flush()
        return venda

    async def atualizar(self, venda: Venda) -> Venda:
        model = await self._session.get(VendaModel, venda.id)
        if model is None:
            self._session.add(venda_to_model(venda))
        else:
            atualizar_venda_model(model, venda)
        await self._session.flush()
        return venda

    async def buscar_por_codigo_pagamento(self, codigo_pagamento: str) -> Venda | None:
        stmt = select(VendaModel).where(VendaModel.codigo_pagamento == codigo_pagamento)
        model = await self._session.scalar(stmt)
        if model is None:
            return None
        return venda_to_entity(model)
