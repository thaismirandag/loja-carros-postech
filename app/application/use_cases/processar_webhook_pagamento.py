from dataclasses import dataclass

from app.domain.entities.venda import Venda
from app.domain.enums import StatusPagamento, StatusVeiculo
from app.domain.exceptions import VeiculoNaoEncontradoError, VendaNaoEncontradaError
from app.domain.repositories.veiculo_repository import VeiculoRepository
from app.domain.repositories.venda_repository import VendaRepository


@dataclass(frozen=True)
class ProcessarWebhookPagamentoInput:
    codigo_pagamento: str
    status: StatusPagamento


class ProcessarWebhookPagamentoUseCase:
    def __init__(
        self,
        veiculo_repository: VeiculoRepository,
        venda_repository: VendaRepository,
    ) -> None:
        self._veiculo_repository = veiculo_repository
        self._venda_repository = venda_repository

    async def execute(self, dados: ProcessarWebhookPagamentoInput) -> Venda:
        venda = await self._venda_repository.buscar_por_codigo_pagamento(
            dados.codigo_pagamento
        )
        if venda is None:
            raise VendaNaoEncontradaError(dados.codigo_pagamento)

        veiculo = await self._veiculo_repository.buscar_por_id(venda.veiculo_id)
        if veiculo is None:
            raise VeiculoNaoEncontradoError(str(venda.veiculo_id))

        if dados.status == StatusPagamento.PAGO:
            venda.confirmar_pagamento()
            if veiculo.status != StatusVeiculo.VENDIDO:
                veiculo.marcar_como_vendido()
        elif dados.status == StatusPagamento.CANCELADO:
            venda.cancelar_pagamento()
            if veiculo.status != StatusVeiculo.DISPONIVEL:
                veiculo.disponibilizar()
        else:
            return venda

        await self._veiculo_repository.atualizar(veiculo)
        return await self._venda_repository.atualizar(venda)
