from dataclasses import dataclass
from datetime import date
from uuid import UUID

from app.domain.entities.venda import Venda
from app.domain.exceptions import VeiculoNaoEncontradoError
from app.domain.repositories.veiculo_repository import VeiculoRepository
from app.domain.repositories.venda_repository import VendaRepository
from app.domain.value_objects.cpf import CPF


@dataclass(frozen=True)
class EfetuarVendaInput:
    veiculo_id: UUID
    cpf_comprador: str
    data_venda: date


class EfetuarVendaUseCase:
    def __init__(
        self,
        veiculo_repository: VeiculoRepository,
        venda_repository: VendaRepository,
    ) -> None:
        self._veiculo_repository = veiculo_repository
        self._venda_repository = venda_repository

    async def execute(self, dados: EfetuarVendaInput) -> Venda:
        CPF(dados.cpf_comprador)

        veiculo = await self._veiculo_repository.buscar_por_id(dados.veiculo_id)
        if veiculo is None:
            raise VeiculoNaoEncontradoError(str(dados.veiculo_id))

        veiculo.reservar()
        venda = Venda(
            veiculo_id=veiculo.id,
            cpf_comprador=dados.cpf_comprador,
            data_venda=dados.data_venda,
        )

        await self._veiculo_repository.atualizar(veiculo)
        return await self._venda_repository.salvar(venda)
