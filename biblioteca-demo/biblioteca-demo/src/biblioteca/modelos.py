from dataclasses import dataclass
from datetime import date


@dataclass
class Livro:
    titulo: str
    autor: str
    disponivel: bool = True


@dataclass
class Emprestimo:
    livro: Livro
    membro: str
    data_emprestimo: date
    data_prevista: date
    data_devolucao: date | None = None
