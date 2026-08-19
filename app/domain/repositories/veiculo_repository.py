from abc import ABC, abstractmethod
from uuid import UUID

from app.domain.entities.veiculo import Veiculo
from app.domain.enums import StatusVeiculo


class VeiculoRepository(ABC):
    @abstractmethod
    async def salvar(self, veiculo: Veiculo) -> Veiculo:
        raise NotImplementedError

    @abstractmethod
    async def buscar_por_id(self, veiculo_id: UUID) -> Veiculo | None:
        raise NotImplementedError

    @abstractmethod
    async def atualizar(self, veiculo: Veiculo) -> Veiculo:
        raise NotImplementedError

    @abstractmethod
    async def listar_por_status_ordenado_por_preco(
        self,
        status: StatusVeiculo,
    ) -> list[Veiculo]:
        raise NotImplementedError
