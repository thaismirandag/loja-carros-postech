from dataclasses import dataclass
from decimal import Decimal

from app.domain.entities.veiculo import Veiculo
from app.domain.repositories.veiculo_repository import VeiculoRepository


@dataclass(frozen=True)
class CadastrarVeiculoInput:
    marca: str
    modelo: str
    ano: int
    cor: str
    preco: Decimal


class CadastrarVeiculoUseCase:
    def __init__(self, veiculo_repository: VeiculoRepository) -> None:
        self._veiculo_repository = veiculo_repository

    async def execute(self, dados: CadastrarVeiculoInput) -> Veiculo:
        veiculo = Veiculo(
            marca=dados.marca,
            modelo=dados.modelo,
            ano=dados.ano,
            cor=dados.cor,
            preco=dados.preco,
        )
        return await self._veiculo_repository.salvar(veiculo)
