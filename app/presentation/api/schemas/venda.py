from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.domain.enums import StatusPagamento


class EfetuarVendaRequest(BaseModel):
    cpf_comprador: str = Field(
        ...,
        description="CPF do comprador, com 11 dígitos (com ou sem máscara)",
        examples=["52998224725"],
    )
    data_venda: date = Field(..., examples=["2026-08-18"])


class VendaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    veiculo_id: UUID
    cpf_comprador: str
    data_venda: date
    codigo_pagamento: str
    status_pagamento: StatusPagamento
