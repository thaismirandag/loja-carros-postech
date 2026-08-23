class DomainError(Exception):
    pass

class VeiculoNaoEncontradoError(DomainError):
    def __init__(self, veiculo_id: str) -> None:
        super().__init__(f"Veículo não encontrado: {veiculo_id}")
        self.veiculo_id = veiculo_id


class VeiculoNaoDisponivelError(DomainError):
    def __init__(self, motivo: str) -> None:
        super().__init__(motivo)


class VeiculoNaoEditavelError(DomainError):
    def __init__(self) -> None:
        super().__init__("Somente veículos disponíveis podem ser editados")


class DadosVeiculoInvalidosError(DomainError):
    pass


class CPFInvalidoError(DomainError):
    def __init__(self) -> None:
        super().__init__("CPF deve conter 11 dígitos")


class VendaNaoEncontradaError(DomainError):
    def __init__(self, codigo_pagamento: str) -> None:
        super().__init__(f"Venda não encontrada para o pagamento: {codigo_pagamento}")
        self.codigo_pagamento = codigo_pagamento


class PagamentoJaProcessadoError(DomainError):
    def __init__(self, status_atual: str) -> None:
        super().__init__(f"Pagamento já processado com status: {status_atual}")
        self.status_atual = status_atual
