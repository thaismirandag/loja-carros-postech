from enum import Enum

from pydantic import BaseModel, Field


class StatusWebhookPagamento(str, Enum):
    PAGO = "pago"
    CANCELADO = "cancelado"


class WebhookPagamentoRequest(BaseModel):
    codigo_pagamento: str = Field(
        ...,
        description="Código gerado no momento da venda",
        examples=["a1b2c3d4e5f6"],
    )
    status: StatusWebhookPagamento = Field(
        ...,
        description="Resultado do processamento do pagamento",
        examples=["pago"],
    )
