from decimal import Decimal

import pytest

from app.domain.entities.veiculo import Veiculo
from app.domain.enums import StatusVeiculo
from app.domain.exceptions import (
    DadosVeiculoInvalidosError,
    VeiculoNaoDisponivelError,
    VeiculoNaoEditavelError,
)


def test_cadastra_veiculo_disponivel() -> None:
    veiculo = Veiculo(
        marca="Toyota",
        modelo="Corolla",
        ano=2022,
        cor="Prata",
        preco=Decimal("89900.00"),
    )
    assert veiculo.status == StatusVeiculo.DISPONIVEL


def test_rejeita_preco_zero() -> None:
    with pytest.raises(DadosVeiculoInvalidosError):
        Veiculo(
            marca="Toyota",
            modelo="Corolla",
            ano=2022,
            cor="Prata",
            preco=Decimal(0),
        )


def test_nao_edita_veiculo_reservado() -> None:
    veiculo = Veiculo(
        marca="Toyota",
        modelo="Corolla",
        ano=2022,
        cor="Prata",
        preco=Decimal("89900.00"),
    )
    veiculo.reservar()
    with pytest.raises(VeiculoNaoEditavelError):
        veiculo.atualizar("Honda", "Civic", 2021, "Preto", Decimal(95000))


def test_nao_vende_veiculo_ja_reservado() -> None:
    veiculo = Veiculo(
        marca="Toyota",
        modelo="Corolla",
        ano=2022,
        cor="Prata",
        preco=Decimal("89900.00"),
    )
    veiculo.reservar()
    with pytest.raises(VeiculoNaoDisponivelError):
        veiculo.reservar()


def test_pagamento_confirmado_marca_vendido() -> None:
    veiculo = Veiculo(
        marca="Toyota",
        modelo="Corolla",
        ano=2022,
        cor="Prata",
        preco=Decimal("89900.00"),
    )
    veiculo.reservar()
    veiculo.marcar_como_vendido()
    assert veiculo.status == StatusVeiculo.VENDIDO


def test_pagamento_cancelado_volta_a_disponivel() -> None:
    veiculo = Veiculo(
        marca="Toyota",
        modelo="Corolla",
        ano=2022,
        cor="Prata",
        preco=Decimal("89900.00"),
    )
    veiculo.reservar()
    veiculo.disponibilizar()
    assert veiculo.status == StatusVeiculo.DISPONIVEL
