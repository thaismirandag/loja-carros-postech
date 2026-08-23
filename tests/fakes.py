from uuid import UUID

from app.domain.entities.veiculo import Veiculo
from app.domain.entities.venda import Venda
from app.domain.enums import StatusVeiculo
from app.domain.repositories.veiculo_repository import VeiculoRepository
from app.domain.repositories.venda_repository import VendaRepository


class FakeVeiculoRepository(VeiculoRepository):
    def __init__(self) -> None:
        self._dados: dict[str, Veiculo] = {}

    async def salvar(self, veiculo: Veiculo) -> Veiculo:
        self._dados[str(veiculo.id)] = veiculo
        return veiculo

    async def buscar_por_id(self, veiculo_id: UUID) -> Veiculo | None:
        return self._dados.get(str(veiculo_id))

    async def atualizar(self, veiculo: Veiculo) -> Veiculo:
        self._dados[str(veiculo.id)] = veiculo
        return veiculo

    async def listar_por_status_ordenado_por_preco(
        self,
        status: StatusVeiculo,
    ) -> list[Veiculo]:
        veiculos = [item for item in self._dados.values() if item.status == status]
        return sorted(veiculos, key=lambda veiculo: veiculo.preco)


class FakeVendaRepository(VendaRepository):
    def __init__(self) -> None:
        self._dados: dict[str, Venda] = {}

    async def salvar(self, venda: Venda) -> Venda:
        self._dados[str(venda.id)] = venda
        return venda

    async def atualizar(self, venda: Venda) -> Venda:
        self._dados[str(venda.id)] = venda
        return venda

    async def buscar_por_codigo_pagamento(self, codigo_pagamento: str) -> Venda | None:
        for venda in self._dados.values():
            if venda.codigo_pagamento == codigo_pagamento:
                return venda
        return None
