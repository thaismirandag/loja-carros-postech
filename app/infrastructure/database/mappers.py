from app.domain.entities.veiculo import Veiculo
from app.domain.entities.venda import Venda
from app.domain.enums import StatusPagamento, StatusVeiculo
from app.infrastructure.database.models import VeiculoModel, VendaModel


def veiculo_to_model(veiculo: Veiculo) -> VeiculoModel:
    return VeiculoModel(
        id=veiculo.id,
        marca=veiculo.marca,
        modelo=veiculo.modelo,
        ano=veiculo.ano,
        cor=veiculo.cor,
        preco=veiculo.preco,
        status=veiculo.status.value,
        created_at=veiculo.created_at,
        updated_at=veiculo.updated_at,
    )


def veiculo_to_entity(model: VeiculoModel) -> Veiculo:
    return Veiculo(
        id=model.id,
        marca=model.marca,
        modelo=model.modelo,
        ano=model.ano,
        cor=model.cor,
        preco=model.preco,
        status=StatusVeiculo(model.status),
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def atualizar_veiculo_model(model: VeiculoModel, veiculo: Veiculo) -> None:
    model.marca = veiculo.marca
    model.modelo = veiculo.modelo
    model.ano = veiculo.ano
    model.cor = veiculo.cor
    model.preco = veiculo.preco
    model.status = veiculo.status.value
    model.updated_at = veiculo.updated_at


def venda_to_model(venda: Venda) -> VendaModel:
    return VendaModel(
        id=venda.id,
        veiculo_id=venda.veiculo_id,
        cpf_comprador=venda.cpf_comprador,
        data_venda=venda.data_venda,
        codigo_pagamento=venda.codigo_pagamento,
        status_pagamento=venda.status_pagamento.value,
        created_at=venda.created_at,
        updated_at=venda.updated_at,
    )


def venda_to_entity(model: VendaModel) -> Venda:
    return Venda(
        id=model.id,
        veiculo_id=model.veiculo_id,
        cpf_comprador=model.cpf_comprador,
        data_venda=model.data_venda,
        codigo_pagamento=model.codigo_pagamento,
        status_pagamento=StatusPagamento(model.status_pagamento),
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def atualizar_venda_model(model: VendaModel, venda: Venda) -> None:
    model.status_pagamento = venda.status_pagamento.value
    model.updated_at = venda.updated_at
