from collections.abc import AsyncIterator

import pytest
from httpx import ASGITransport, AsyncClient

from app.application.use_cases.buscar_veiculo import BuscarVeiculoUseCase
from app.application.use_cases.cadastrar_veiculo import CadastrarVeiculoUseCase
from app.application.use_cases.editar_veiculo import EditarVeiculoUseCase
from app.application.use_cases.efetuar_venda import EfetuarVendaUseCase
from app.application.use_cases.listar_veiculos_a_venda import (
    ListarVeiculosAVendaUseCase,
)
from app.application.use_cases.listar_veiculos_vendidos import (
    ListarVeiculosVendidosUseCase,
)
from app.application.use_cases.processar_webhook_pagamento import (
    ProcessarWebhookPagamentoUseCase,
)
from app.presentation.api.app import create_app
from app.presentation.api.dependencies import (
    get_buscar_veiculo_use_case,
    get_cadastrar_veiculo_use_case,
    get_editar_veiculo_use_case,
    get_efetuar_venda_use_case,
    get_listar_a_venda_use_case,
    get_listar_vendidos_use_case,
    get_processar_webhook_use_case,
)
from tests.fakes import FakeVeiculoRepository, FakeVendaRepository

VEICULO_PAYLOAD = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2022,
    "cor": "Prata",
    "preco": "89900.00",
}


@pytest.fixture
async def client() -> AsyncIterator[AsyncClient]:
    veiculo_repo = FakeVeiculoRepository()
    venda_repo = FakeVendaRepository()
    application = create_app()
    application.dependency_overrides[get_cadastrar_veiculo_use_case] = (
        lambda: CadastrarVeiculoUseCase(veiculo_repo)
    )
    application.dependency_overrides[get_editar_veiculo_use_case] = (
        lambda: EditarVeiculoUseCase(veiculo_repo)
    )
    application.dependency_overrides[get_buscar_veiculo_use_case] = (
        lambda: BuscarVeiculoUseCase(veiculo_repo)
    )
    application.dependency_overrides[get_listar_a_venda_use_case] = (
        lambda: ListarVeiculosAVendaUseCase(veiculo_repo)
    )
    application.dependency_overrides[get_listar_vendidos_use_case] = (
        lambda: ListarVeiculosVendidosUseCase(veiculo_repo)
    )
    application.dependency_overrides[get_efetuar_venda_use_case] = (
        lambda: EfetuarVendaUseCase(veiculo_repo, venda_repo)
    )
    application.dependency_overrides[get_processar_webhook_use_case] = (
        lambda: ProcessarWebhookPagamentoUseCase(veiculo_repo, venda_repo)
    )
    transport = ASGITransport(app=application)
    async with AsyncClient(transport=transport, base_url="http://test") as http:
        yield http


async def test_health(client: AsyncClient) -> None:
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_cadastrar_e_listar_a_venda(client: AsyncClient) -> None:
    criado = await client.post("/veiculos", json=VEICULO_PAYLOAD)
    assert criado.status_code == 201
    lista = await client.get("/veiculos/a-venda")
    assert lista.status_code == 200
    assert len(lista.json()) == 1
    assert lista.json()[0]["marca"] == "Toyota"


async def test_fluxo_venda_e_pagamento(client: AsyncClient) -> None:
    criado = await client.post("/veiculos", json=VEICULO_PAYLOAD)
    veiculo_id = criado.json()["id"]

    venda = await client.post(
        f"/veiculos/{veiculo_id}/venda",
        json={"cpf_comprador": "52998224725", "data_venda": "2026-08-18"},
    )
    assert venda.status_code == 201
    codigo = venda.json()["codigo_pagamento"]

    a_venda = await client.get("/veiculos/a-venda")
    assert a_venda.json() == []

    webhook = await client.post(
        "/webhooks/pagamento",
        json={"codigo_pagamento": codigo, "status": "pago"},
    )
    assert webhook.status_code == 200
    assert webhook.json()["status_pagamento"] == "pago"

    vendidos = await client.get("/veiculos/vendidos")
    assert len(vendidos.json()) == 1


async def test_nao_edita_depois_da_reserva(client: AsyncClient) -> None:
    criado = await client.post("/veiculos", json=VEICULO_PAYLOAD)
    veiculo_id = criado.json()["id"]
    await client.post(
        f"/veiculos/{veiculo_id}/venda",
        json={"cpf_comprador": "52998224725", "data_venda": "2026-08-18"},
    )
    edicao = await client.put(
        f"/veiculos/{veiculo_id}",
        json={**VEICULO_PAYLOAD, "cor": "Azul"},
    )
    assert edicao.status_code == 409


async def test_webhook_pagamento_inexistente(client: AsyncClient) -> None:
    response = await client.post(
        "/webhooks/pagamento",
        json={"codigo_pagamento": "inexistente", "status": "pago"},
    )
    assert response.status_code == 404
