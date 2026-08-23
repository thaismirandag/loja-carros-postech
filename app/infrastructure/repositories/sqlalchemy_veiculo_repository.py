from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.veiculo import Veiculo
from app.domain.enums import StatusVeiculo
from app.domain.repositories.veiculo_repository import VeiculoRepository
from app.infrastructure.database.mappers import (
    atualizar_veiculo_model,
    veiculo_to_entity,
    veiculo_to_model,
)
from app.infrastructure.database.models import VeiculoModel


class SQLAlchemyVeiculoRepository(VeiculoRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def salvar(self, veiculo: Veiculo) -> Veiculo:
        self._session.add(veiculo_to_model(veiculo))
        await self._session.flush()
        return veiculo

    async def buscar_por_id(self, veiculo_id: UUID) -> Veiculo | None:
        model = await self._session.get(VeiculoModel, veiculo_id)
        if model is None:
            return None
        return veiculo_to_entity(model)

    async def atualizar(self, veiculo: Veiculo) -> Veiculo:
        model = await self._session.get(VeiculoModel, veiculo.id)
        if model is None:
            self._session.add(veiculo_to_model(veiculo))
        else:
            atualizar_veiculo_model(model, veiculo)
        await self._session.flush()
        return veiculo

    async def listar_por_status_ordenado_por_preco(
        self,
        status: StatusVeiculo,
    ) -> list[Veiculo]:
        stmt = (
            select(VeiculoModel)
            .where(VeiculoModel.status == status.value)
            .order_by(VeiculoModel.preco.asc())
        )
        result = await self._session.scalars(stmt)
        return [veiculo_to_entity(model) for model in result.all()]
