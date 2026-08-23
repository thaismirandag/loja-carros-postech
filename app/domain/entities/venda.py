from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from uuid import UUID, uuid4

from app.domain.enums import StatusPagamento
from app.domain.exceptions import PagamentoJaProcessadoError
from app.domain.value_objects.cpf import CPF


@dataclass
class Venda:
    veiculo_id: UUID
    cpf_comprador: str
    data_venda: date
    id: UUID = field(default_factory=uuid4)
    codigo_pagamento: str = field(default_factory=lambda: uuid4().hex)
    status_pagamento: StatusPagamento = StatusPagamento.PENDENTE
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def __post_init__(self) -> None:
        cpf = CPF(self.cpf_comprador)
        self.cpf_comprador = cpf.valor

    def confirmar_pagamento(self) -> None:
        if self.status_pagamento == StatusPagamento.PAGO:
            return
        if self.status_pagamento == StatusPagamento.CANCELADO:
            raise PagamentoJaProcessadoError(self.status_pagamento.value)
        self.status_pagamento = StatusPagamento.PAGO
        self.updated_at = datetime.now(UTC)

    def cancelar_pagamento(self) -> None:
        if self.status_pagamento == StatusPagamento.CANCELADO:
            return
        if self.status_pagamento == StatusPagamento.PAGO:
            raise PagamentoJaProcessadoError(self.status_pagamento.value)
        self.status_pagamento = StatusPagamento.CANCELADO
        self.updated_at = datetime.now(UTC)
