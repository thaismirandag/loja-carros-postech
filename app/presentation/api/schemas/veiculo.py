from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_serializer

from app.domain.enums import StatusVeiculo


class VeiculoCreateRequest(BaseModel):
    marca: str = Field(..., min_length=1, examples=["Toyota"])
    modelo: str = Field(..., min_length=1, examples=["Corolla"])
    ano: int = Field(..., ge=1900, examples=[2022])
    cor: str = Field(..., min_length=1, examples=["Prata"])
    preco: Decimal = Field(..., gt=0, examples=["89900.00"])


class VeiculoUpdateRequest(VeiculoCreateRequest):
    pass


class VeiculoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    marca: str
    modelo: str
    ano: int
    cor: str
    preco: Decimal
    status: StatusVeiculo

    @field_serializer("preco")
    def serialize_preco(self, preco: Decimal) -> str:
        return f"{preco:.2f}"
