from uuid import UUID

from fastapi import APIRouter, Depends, status

from app.application.use_cases.buscar_veiculo import BuscarVeiculoUseCase
from app.application.use_cases.cadastrar_veiculo import (
    CadastrarVeiculoInput,
    CadastrarVeiculoUseCase,
)
from app.application.use_cases.editar_veiculo import EditarVeiculoInput, EditarVeiculoUseCase
from app.application.use_cases.efetuar_venda import EfetuarVendaInput, EfetuarVendaUseCase
from app.application.use_cases.listar_veiculos_a_venda import ListarVeiculosAVendaUseCase
from app.application.use_cases.listar_veiculos_vendidos import (
    ListarVeiculosVendidosUseCase,
)
from app.presentation.api.dependencies import (
    get_buscar_veiculo_use_case,
    get_cadastrar_veiculo_use_case,
    get_editar_veiculo_use_case,
    get_efetuar_venda_use_case,
    get_listar_a_venda_use_case,
    get_listar_vendidos_use_case,
)
from app.presentation.api.schemas.common import ErrorResponse
from app.presentation.api.schemas.veiculo import (
    VeiculoCreateRequest,
    VeiculoResponse,
    VeiculoUpdateRequest,
)
from app.presentation.api.schemas.venda import EfetuarVendaRequest, VendaResponse

router = APIRouter(prefix="/veiculos", tags=["Veículos"])

_erros_comuns = {
    404: {"model": ErrorResponse},
    409: {"model": ErrorResponse},
    422: {"model": ErrorResponse},
}


@router.post(
    "",
    response_model=VeiculoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar veículo para venda",
    responses={422: {"model": ErrorResponse}},
)
async def cadastrar_veiculo(
    payload: VeiculoCreateRequest,
    use_case: CadastrarVeiculoUseCase = Depends(get_cadastrar_veiculo_use_case),
) -> VeiculoResponse:
    veiculo = await use_case.execute(
        CadastrarVeiculoInput(
            marca=payload.marca,
            modelo=payload.modelo,
            ano=payload.ano,
            cor=payload.cor,
            preco=payload.preco,
        )
    )
    return VeiculoResponse.model_validate(veiculo)


@router.get(
    "/a-venda",
    response_model=list[VeiculoResponse],
    summary="Listar veículos à venda",
    description="Retorna veículos com status disponível, ordenados do mais barato para o mais caro.",
)
async def listar_a_venda(
    use_case: ListarVeiculosAVendaUseCase = Depends(get_listar_a_venda_use_case),
) -> list[VeiculoResponse]:
    veiculos = await use_case.execute()
    return [VeiculoResponse.model_validate(veiculo) for veiculo in veiculos]


@router.get(
    "/vendidos",
    response_model=list[VeiculoResponse],
    summary="Listar veículos vendidos",
    description="Retorna veículos com pagamento confirmado, ordenados do mais barato para o mais caro.",
)
async def listar_vendidos(
    use_case: ListarVeiculosVendidosUseCase = Depends(get_listar_vendidos_use_case),
) -> list[VeiculoResponse]:
    veiculos = await use_case.execute()
    return [VeiculoResponse.model_validate(veiculo) for veiculo in veiculos]


@router.get(
    "/{veiculo_id}",
    response_model=VeiculoResponse,
    summary="Buscar veículo por ID",
    responses={404: {"model": ErrorResponse}},
)
async def buscar_veiculo(
    veiculo_id: UUID,
    use_case: BuscarVeiculoUseCase = Depends(get_buscar_veiculo_use_case),
) -> VeiculoResponse:
    veiculo = await use_case.execute(veiculo_id)
    return VeiculoResponse.model_validate(veiculo)


@router.put(
    "/{veiculo_id}",
    response_model=VeiculoResponse,
    summary="Editar dados do veículo",
    description="Somente veículos disponíveis podem ser editados.",
    responses=_erros_comuns,
)
async def editar_veiculo(
    veiculo_id: UUID,
    payload: VeiculoUpdateRequest,
    use_case: EditarVeiculoUseCase = Depends(get_editar_veiculo_use_case),
) -> VeiculoResponse:
    veiculo = await use_case.execute(
        EditarVeiculoInput(
            veiculo_id=veiculo_id,
            marca=payload.marca,
            modelo=payload.modelo,
            ano=payload.ano,
            cor=payload.cor,
            preco=payload.preco,
        )
    )
    return VeiculoResponse.model_validate(veiculo)


@router.post(
    "/{veiculo_id}/venda",
    response_model=VendaResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Efetuar venda de um veículo",
    description=(
        "Reserva o veículo e gera um codigo_pagamento para o processador de pagamento. "
        "O veículo só entra na listagem de vendidos após o webhook confirmar o pagamento."
    ),
    responses=_erros_comuns,
)
async def efetuar_venda(
    veiculo_id: UUID,
    payload: EfetuarVendaRequest,
    use_case: EfetuarVendaUseCase = Depends(get_efetuar_venda_use_case),
) -> VendaResponse:
    venda = await use_case.execute(
        EfetuarVendaInput(
            veiculo_id=veiculo_id,
            cpf_comprador=payload.cpf_comprador,
            data_venda=payload.data_venda,
        )
    )
    return VendaResponse.model_validate(venda)
