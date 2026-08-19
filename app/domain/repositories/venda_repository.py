from abc import ABC, abstractmethod

from app.domain.entities.venda import Venda


class VendaRepository(ABC):
    @abstractmethod
    async def salvar(self, venda: Venda) -> Venda:
        raise NotImplementedError

    @abstractmethod
    async def atualizar(self, venda: Venda) -> Venda:
        raise NotImplementedError

    @abstractmethod
    async def buscar_por_codigo_pagamento(self, codigo_pagamento: str) -> Venda | None:
        raise NotImplementedError
