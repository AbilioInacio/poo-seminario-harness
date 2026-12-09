from datetime import date

import pytest

from biblioteca.biblioteca import Biblioteca


def test_emprestar_livro_disponivel():
    biblioteca = Biblioteca()
    biblioteca.cadastrar_livro("Dom Casmurro", "Machado de Assis")
    emprestimo = biblioteca.emprestar("Dom Casmurro", "Ana", hoje=date(2026, 1, 1))
    assert emprestimo.data_prevista == date(2026, 1, 8)


def test_emprestar_livro_indisponivel():
    biblioteca = Biblioteca()
    biblioteca.cadastrar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.emprestar("Dom Casmurro", "Ana", hoje=date(2026, 1, 1))
    with pytest.raises(ValueError):
        biblioteca.emprestar("Dom Casmurro", "Bruno", hoje=date(2026, 1, 2))


def test_devolver_marca_livro_como_disponivel():
    biblioteca = Biblioteca()
    livro = biblioteca.cadastrar_livro("Dom Casmurro", "Machado de Assis")
    biblioteca.emprestar("Dom Casmurro", "Ana", hoje=date(2026, 1, 1))
    biblioteca.devolver("Dom Casmurro", hoje=date(2026, 1, 5))
    assert livro.disponivel is True
