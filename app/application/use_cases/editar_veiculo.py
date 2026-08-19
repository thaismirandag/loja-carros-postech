from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from app.domain.entities.veiculo import Veiculo
from app.domain.exceptions import VeiculoNaoEncontradoError
from app.domain.repositories.veiculo_repository import VeiculoRepository


@dataclass(frozen=True)
class EditarVeiculoInput:
    veiculo_id: UUID
    marca: str
    modelo: str
    ano: int
    cor: str
    preco: Decimal


class EditarVeiculoUseCase:
    def __init__(self, veiculo_repository: VeiculoRepository) -> None:
        self._veiculo_repository = veiculo_repository

    async def execute(self, dados: EditarVeiculoInput) -> Veiculo:
        veiculo = await self._veiculo_repository.buscar_por_id(dados.veiculo_id)
        if veiculo is None:
            raise VeiculoNaoEncontradoError(str(dados.veiculo_id))

        veiculo.atualizar(
            marca=dados.marca,
            modelo=dados.modelo,
            ano=dados.ano,
            cor=dados.cor,
            preco=dados.preco,
        )
        return await self._veiculo_repository.atualizar(veiculo)
