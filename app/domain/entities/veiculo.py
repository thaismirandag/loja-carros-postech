from dataclasses import dataclass, field
from datetime import UTC, datetime
from decimal import Decimal
from uuid import UUID, uuid4

from app.domain.enums import StatusVeiculo
from app.domain.exceptions import (
    DadosVeiculoInvalidosError,
    VeiculoNaoDisponivelError,
    VeiculoNaoEditavelError,
)


@dataclass
class Veiculo:
    marca: str
    modelo: str
    ano: int
    cor: str
    preco: Decimal
    id: UUID = field(default_factory=uuid4)
    status: StatusVeiculo = StatusVeiculo.DISPONIVEL
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def __post_init__(self) -> None:
        self._validar_dados(self.marca, self.modelo, self.ano, self.cor, self.preco)
        self.marca = self.marca.strip()
        self.modelo = self.modelo.strip()
        self.cor = self.cor.strip()
        self.preco = Decimal(self.preco)

    @staticmethod
    def _validar_dados(
        marca: str,
        modelo: str,
        ano: int,
        cor: str,
        preco: Decimal,
    ) -> None:
        if not marca or not marca.strip():
            raise DadosVeiculoInvalidosError("Marca é obrigatória")
        if not modelo or not modelo.strip():
            raise DadosVeiculoInvalidosError("Modelo é obrigatório")
        if not cor or not cor.strip():
            raise DadosVeiculoInvalidosError("Cor é obrigatória")
        ano_atual = datetime.now(UTC).year
        if ano < 1900 or ano > ano_atual + 1:
            raise DadosVeiculoInvalidosError("Ano do veículo é inválido")
        if Decimal(preco) <= 0:
            raise DadosVeiculoInvalidosError("Preço deve ser maior que zero")

    def pode_editar(self) -> bool:
        return self.status == StatusVeiculo.DISPONIVEL

    def pode_vender(self) -> bool:
        return self.status == StatusVeiculo.DISPONIVEL

    def atualizar(
        self,
        marca: str,
        modelo: str,
        ano: int,
        cor: str,
        preco: Decimal,
    ) -> None:
        if not self.pode_editar():
            raise VeiculoNaoEditavelError()
        self._validar_dados(marca, modelo, ano, cor, preco)
        self.marca = marca.strip()
        self.modelo = modelo.strip()
        self.ano = ano
        self.cor = cor.strip()
        self.preco = Decimal(preco)
        self.updated_at = datetime.now(UTC)

    def reservar(self) -> None:
        if not self.pode_vender():
            raise VeiculoNaoDisponivelError(
                f"Veículo não está disponível para venda (status: {self.status.value})"
            )
        self.status = StatusVeiculo.RESERVADO
        self.updated_at = datetime.now(UTC)

    def marcar_como_vendido(self) -> None:
        if self.status != StatusVeiculo.RESERVADO:
            raise VeiculoNaoDisponivelError(
                "Somente um veículo reservado pode ser marcado como vendido"
            )
        self.status = StatusVeiculo.VENDIDO
        self.updated_at = datetime.now(UTC)

    def disponibilizar(self) -> None:
        if self.status != StatusVeiculo.RESERVADO:
            raise VeiculoNaoDisponivelError(
                "Somente um veículo reservado pode voltar a ficar disponível"
            )
        self.status = StatusVeiculo.DISPONIVEL
        self.updated_at = datetime.now(UTC)
