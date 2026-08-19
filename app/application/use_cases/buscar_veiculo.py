from uuid import UUID

from app.domain.entities.veiculo import Veiculo
from app.domain.exceptions import VeiculoNaoEncontradoError
from app.domain.repositories.veiculo_repository import VeiculoRepository


class BuscarVeiculoUseCase:
    def __init__(self, veiculo_repository: VeiculoRepository) -> None:
        self._veiculo_repository = veiculo_repository

    async def execute(self, veiculo_id: UUID) -> Veiculo:
        veiculo = await self._veiculo_repository.buscar_por_id(veiculo_id)
        if veiculo is None:
            raise VeiculoNaoEncontradoError(str(veiculo_id))
        return veiculo
