from fastapi import APIRouter, Depends

from app.application.use_cases.processar_webhook_pagamento import (
    ProcessarWebhookPagamentoInput,
    ProcessarWebhookPagamentoUseCase,
)
from app.domain.enums import StatusPagamento
from app.presentation.api.dependencies import get_processar_webhook_use_case
from app.presentation.api.schemas.common import ErrorResponse
from app.presentation.api.schemas.pagamento import WebhookPagamentoRequest
from app.presentation.api.schemas.venda import VendaResponse

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])


@router.post(
    "/pagamento",
    response_model=VendaResponse,
    summary="Webhook de pagamento",
    description=(
        "Recebe o resultado do processador de pagamento a partir do codigo_pagamento. "
        "status=pago confirma a venda; status=cancelado devolve o veículo à listagem."
    ),
    responses={
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
        422: {"model": ErrorResponse},
    },
)
async def webhook_pagamento(
    payload: WebhookPagamentoRequest,
    use_case: ProcessarWebhookPagamentoUseCase = Depends(get_processar_webhook_use_case),
) -> VendaResponse:
    venda = await use_case.execute(
        ProcessarWebhookPagamentoInput(
            codigo_pagamento=payload.codigo_pagamento,
            status=StatusPagamento(payload.status.value),
        )
    )
    return VendaResponse.model_validate(venda)
