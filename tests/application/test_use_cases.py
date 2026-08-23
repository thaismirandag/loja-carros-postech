from datetime import date
from decimal import Decimal

import pytest

from app.application.use_cases.cadastrar_veiculo import (
    CadastrarVeiculoInput,
    CadastrarVeiculoUseCase,
)
from app.application.use_cases.editar_veiculo import (
    EditarVeiculoInput,
    EditarVeiculoUseCase,
)
from app.application.use_cases.efetuar_venda import (
    EfetuarVendaInput,
    EfetuarVendaUseCase,
)
from app.application.use_cases.listar_veiculos_a_venda import (
    ListarVeiculosAVendaUseCase,
)
from app.application.use_cases.listar_veiculos_vendidos import (
    ListarVeiculosVendidosUseCase,
)
from app.application.use_cases.processar_webhook_pagamento import (
    ProcessarWebhookPagamentoInput,
    ProcessarWebhookPagamentoUseCase,
)
from app.domain.enums import StatusPagamento, StatusVeiculo
from app.domain.exceptions import VeiculoNaoEditavelError, VendaNaoEncontradaError
from tests.fakes import FakeVeiculoRepository, FakeVendaRepository


def _dados_veiculo(**overrides) -> CadastrarVeiculoInput:
    base = {
        "marca": "Toyota",
        "modelo": "Corolla",
        "ano": 2022,
        "cor": "Prata",
        "preco": Decimal("89900.00"),
    }
    base.update(overrides)
    return CadastrarVeiculoInput(**base)


@pytest.fixture
def veiculo_repo() -> FakeVeiculoRepository:
    return FakeVeiculoRepository()


@pytest.fixture
def venda_repo() -> FakeVendaRepository:
    return FakeVendaRepository()


async def test_cadastrar_e_listar_ordenado_por_preco(veiculo_repo) -> None:
    cadastrar = CadastrarVeiculoUseCase(veiculo_repo)
    await cadastrar.execute(_dados_veiculo(modelo="Caro", preco=Decimal(120000)))
    await cadastrar.execute(_dados_veiculo(modelo="Barato", preco=Decimal(50000)))

    lista = await ListarVeiculosAVendaUseCase(veiculo_repo).execute()
    assert [item.modelo for item in lista] == ["Barato", "Caro"]


async def test_nao_edita_veiculo_reservado(veiculo_repo, venda_repo) -> None:
    veiculo = await CadastrarVeiculoUseCase(veiculo_repo).execute(_dados_veiculo())
    await EfetuarVendaUseCase(veiculo_repo, venda_repo).execute(
        EfetuarVendaInput(
            veiculo_id=veiculo.id,
            cpf_comprador="52998224725",
            data_venda=date(2026, 8, 18),
        )
    )
    with pytest.raises(VeiculoNaoEditavelError):
        await EditarVeiculoUseCase(veiculo_repo).execute(
            EditarVeiculoInput(
                veiculo_id=veiculo.id,
                marca="Honda",
                modelo="Civic",
                ano=2021,
                cor="Preto",
                preco=Decimal(95000),
            )
        )


async def test_venda_reserva_e_some_da_listagem(veiculo_repo, venda_repo) -> None:
    veiculo = await CadastrarVeiculoUseCase(veiculo_repo).execute(_dados_veiculo())
    venda = await EfetuarVendaUseCase(veiculo_repo, venda_repo).execute(
        EfetuarVendaInput(
            veiculo_id=veiculo.id,
            cpf_comprador="52998224725",
            data_venda=date(2026, 8, 18),
        )
    )
    atualizado = await veiculo_repo.buscar_por_id(veiculo.id)
    assert atualizado is not None
    assert atualizado.status == StatusVeiculo.RESERVADO
    assert venda.status_pagamento == StatusPagamento.PENDENTE
    assert await ListarVeiculosAVendaUseCase(veiculo_repo).execute() == []
    assert await ListarVeiculosVendidosUseCase(veiculo_repo).execute() == []


async def test_webhook_pago_vai_para_vendidos(veiculo_repo, venda_repo) -> None:
    veiculo = await CadastrarVeiculoUseCase(veiculo_repo).execute(_dados_veiculo())
    venda = await EfetuarVendaUseCase(veiculo_repo, venda_repo).execute(
        EfetuarVendaInput(
            veiculo_id=veiculo.id,
            cpf_comprador="52998224725",
            data_venda=date(2026, 8, 18),
        )
    )
    await ProcessarWebhookPagamentoUseCase(veiculo_repo, venda_repo).execute(
        ProcessarWebhookPagamentoInput(
            codigo_pagamento=venda.codigo_pagamento,
            status=StatusPagamento.PAGO,
        )
    )
    vendidos = await ListarVeiculosVendidosUseCase(veiculo_repo).execute()
    assert len(vendidos) == 1
    assert vendidos[0].status == StatusVeiculo.VENDIDO


async def test_webhook_cancelado_volta_a_venda(veiculo_repo, venda_repo) -> None:
    veiculo = await CadastrarVeiculoUseCase(veiculo_repo).execute(_dados_veiculo())
    venda = await EfetuarVendaUseCase(veiculo_repo, venda_repo).execute(
        EfetuarVendaInput(
            veiculo_id=veiculo.id,
            cpf_comprador="52998224725",
            data_venda=date(2026, 8, 18),
        )
    )
    await ProcessarWebhookPagamentoUseCase(veiculo_repo, venda_repo).execute(
        ProcessarWebhookPagamentoInput(
            codigo_pagamento=venda.codigo_pagamento,
            status=StatusPagamento.CANCELADO,
        )
    )
    lista = await ListarVeiculosAVendaUseCase(veiculo_repo).execute()
    assert len(lista) == 1
    assert lista[0].status == StatusVeiculo.DISPONIVEL


async def test_webhook_codigo_inexistente(veiculo_repo, venda_repo) -> None:
    with pytest.raises(VendaNaoEncontradaError):
        await ProcessarWebhookPagamentoUseCase(veiculo_repo, venda_repo).execute(
            ProcessarWebhookPagamentoInput(
                codigo_pagamento="nao-existe",
                status=StatusPagamento.PAGO,
            )
        )
