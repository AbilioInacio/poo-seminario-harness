# AGENTS.md — Biblioteca Demo

## Visão geral
Sistema didático de biblioteca em Python 3.10+. O objetivo do projeto é
praticar POO com responsabilidades bem separadas.

## Comandos
- Instalar dependências: `pip install -r requirements.txt`
- Rodar os testes: `pytest -q`
- Antes de dar qualquer tarefa por concluída, `pytest -q` deve passar.

## Arquitetura (respeite as camadas)
- `src/biblioteca/modelos.py`: entidades de dados (`Livro`, `Emprestimo`).
  Sem regras de negócio complexas.
- `src/biblioteca/servicos/`: regras de negócio, **uma classe por
  responsabilidade** (ex.: `CalculadoraDeMulta`).
- `src/biblioteca/biblioteca.py`: classe que coordena o fluxo. Ela **não deve
  conter regras de cálculo**: delega a classes de `servicos/`.
- Dependências entre objetos são recebidas pelo construtor (injeção de
  dependência), com valor padrão quando fizer sentido.

## Convenções de código
- Nomes de classes, métodos e variáveis em português. Classes em PascalCase,
  o resto em snake_case.
- Type hints em todas as assinaturas públicas.
- Dinheiro é sempre `decimal.Decimal`, nunca `float`.
- Código de domínio não usa `print`: retorna valores ou lança exceções.
- Nada de números mágicos: valores de regra viram constantes de classe nomeadas.
- Responsabilidade única: se uma classe ganha um segundo motivo para mudar,
  extraia outra classe.

## Testes
- Todo comportamento novo exige teste em `tests/` (pytest), incluindo o caso
  limite (por exemplo, devolução no prazo = multa zero).
- Nunca altere testes existentes para fazê-los passar.

## Limites
- Não adicione dependências sem perguntar.
- Não altere o `README.md`.
- Mantenha a mudança pequena e focada na tarefa pedida.

## Ao finalizar
Responda com: (1) arquivos alterados, (2) decisões de design em até 3 linhas,
(3) resultado do `pytest -q`.
