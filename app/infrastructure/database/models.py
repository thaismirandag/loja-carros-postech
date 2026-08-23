from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.base import Base


class VeiculoModel(Base):
    __tablename__ = "veiculos"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    marca: Mapped[str] = mapped_column(String(100), nullable=False)
    modelo: Mapped[str] = mapped_column(String(100), nullable=False)
    ano: Mapped[int] = mapped_column(nullable=False)
    cor: Mapped[str] = mapped_column(String(50), nullable=False)
    preco: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class VendaModel(Base):
    __tablename__ = "vendas"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    veiculo_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("veiculos.id"),
        nullable=False,
        index=True,
    )
    cpf_comprador: Mapped[str] = mapped_column(String(11), nullable=False)
    data_venda: Mapped[date] = mapped_column(Date, nullable=False)
    codigo_pagamento: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    status_pagamento: Mapped[str] = mapped_column(String(20), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
