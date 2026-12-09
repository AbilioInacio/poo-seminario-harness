from datetime import date, timedelta

from .modelos import Emprestimo, Livro
from .servicos.calculadora_de_multa import CalculadoraDeMulta


class Biblioteca:
    PRAZO_DIAS = 7

    def __init__(self, calculadora_de_multa: CalculadoraDeMulta | None = None):
        self.livros = []
        self.emprestimos = []
        self._calculadora_de_multa = calculadora_de_multa or CalculadoraDeMulta()

    def cadastrar_livro(self, titulo, autor):
        livro = Livro(titulo, autor)
        self.livros.append(livro)
        return livro

    def emprestar(self, titulo, membro, hoje=None):
        hoje = hoje or date.today()
        for livro in self.livros:
            if livro.titulo == titulo and livro.disponivel:
                livro.disponivel = False
                emprestimo = Emprestimo(
                    livro, membro, hoje, hoje + timedelta(days=self.PRAZO_DIAS)
                )
                self.emprestimos.append(emprestimo)
                print(f"{membro} pegou '{titulo}'")
                return emprestimo
        raise ValueError("Livro indisponível")

    def devolver(self, titulo, hoje=None):
        hoje = hoje or date.today()
        for emprestimo in self.emprestimos:
            if emprestimo.livro.titulo == titulo and emprestimo.data_devolucao is None:
                emprestimo.data_devolucao = hoje
                emprestimo.livro.disponivel = True
                emprestimo.multa = self._calculadora_de_multa.calcular(
                    emprestimo.data_prevista, hoje
                )
                print(f"'{titulo}' devolvido")
                return emprestimo
        raise ValueError("Empréstimo não encontrado")
