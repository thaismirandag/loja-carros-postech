from dataclasses import dataclass

from app.domain.exceptions import CPFInvalidoError


@dataclass(frozen=True)
class CPF:
    valor: str

    def __post_init__(self) -> None:
        digits = "".join(char for char in self.valor if char.isdigit())
        if len(digits) != 11:
            raise CPFInvalidoError()
        object.__setattr__(self, "valor", digits)

    def __str__(self) -> str:
        return self.valor
