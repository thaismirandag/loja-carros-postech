from app.domain.entities.veiculo import Veiculo
from app.domain.enums import StatusVeiculo
from app.domain.repositories.veiculo_repository import VeiculoRepository


class ListarVeiculosAVendaUseCase:
    def __init__(self, veiculo_repository: VeiculoRepository) -> None:
        self._veiculo_repository = veiculo_repository

    async def execute(self) -> list[Veiculo]:
        return await self._veiculo_repository.listar_por_status_ordenado_por_preco(
            StatusVeiculo.DISPONIVEL
        )
