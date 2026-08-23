from datetime import date
from uuid import uuid4

import pytest

from app.domain.entities.venda import Venda
from app.domain.enums import StatusPagamento
from app.domain.exceptions import CPFInvalidoError, PagamentoJaProcessadoError
from app.domain.value_objects.cpf import CPF


def test_cpf_remove_mascara() -> None:
    assert CPF("529.982.247-25").valor == "52998224725"


def test_cpf_invalido() -> None:
    with pytest.raises(CPFInvalidoError):
        CPF("123")


def test_venda_nasce_pendente() -> None:
    venda = Venda(
        veiculo_id=uuid4(),
        cpf_comprador="529.982.247-25",
        data_venda=date(2026, 8, 18),
    )
    assert venda.status_pagamento == StatusPagamento.PENDENTE
    assert venda.cpf_comprador == "52998224725"
    assert venda.codigo_pagamento


def test_confirmar_pagamento_e_idempotente() -> None:
    venda = Venda(
        veiculo_id=uuid4(),
        cpf_comprador="52998224725",
        data_venda=date(2026, 8, 18),
    )
    venda.confirmar_pagamento()
    venda.confirmar_pagamento()
    assert venda.status_pagamento == StatusPagamento.PAGO


def test_nao_cancela_pagamento_ja_confirmado() -> None:
    venda = Venda(
        veiculo_id=uuid4(),
        cpf_comprador="52998224725",
        data_venda=date(2026, 8, 18),
    )
    venda.confirmar_pagamento()
    with pytest.raises(PagamentoJaProcessadoError):
        venda.cancelar_pagamento()
