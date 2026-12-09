from datetime import date
from decimal import Decimal

from biblioteca.biblioteca import Biblioteca
from biblioteca.servicos.calculadora_de_multa import CalculadoraDeMulta


def test_multa_zero_quando_devolvido_no_prazo():
    calculadora = CalculadoraDeMulta()
    assert calculadora.calcular(date(2026, 1, 8), date(2026, 1, 8)) == Decimal("0")


def test_multa_de_dois_reais_por_dia_de_atraso():
    calculadora = CalculadoraDeMulta()
    assert calculadora.calcular(date(2026, 1, 8), date(2026, 1, 11)) == Decimal("6.00")


def test_devolucao_atrasada_registra_multa_no_emprestimo():
    biblioteca = Biblioteca()
    biblioteca.cadastrar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.emprestar("Dom Casmurro", "Ana", hoje=date(2026, 1, 1))
    emprestimo = biblioteca.devolver("Dom Casmurro", hoje=date(2026, 1, 10))
    assert emprestimo.multa == Decimal("4.00")
