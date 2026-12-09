# Biblioteca Demo: AGENTS.md na prática

Projeto didático do seminário da **Avaliação 2** de **Programação Orientada a
Objetos** (Bacharelado em Ciência da Computação, 2026/2).

**Integrantes:** Abílio Inácio e Cilênio Ribeiro

## Do que se trata

Este repositório acompanha o seminário *Desenvolvimento de software com
agentes de IA: contexto de repositório, Skills e arquivos Markdown*, baseado
no artigo:

> GALSTER, M.; MOHSENIMOFIDI, S.; LULLA, J. L.; ABUBAKAR, M. A.; TREUDE, C.;
> BALTES, S. **Configuring Agentic AI Coding Tools: An Exploratory Study.**
> In: 3rd ACM International Conference on AI-Powered Software (AIware '26),
> Montreal, 2026, p. 11–20. DOI:
> [10.1145/3805760.3814887](https://doi.org/10.1145/3805760.3814887)

O artigo mapeia oito mecanismos de configuração de agentes de programação
(Context Files, Skills, Subagents, Commands, Rules, Settings, Hooks e MCP) e
analisa como eles são adotados em 2.853 repositórios do GitHub. Ele mede
**adoção**, e não a qualidade do código gerado.

**Questão orientadora do seminário:** como arquivos de contexto, Skills e
Subagents orientam agentes de programação e influenciam a consistência do
projeto e a qualidade do código?

## O que este projeto demonstra

Uma demonstração em pequena escala de como um arquivo **AGENTS.md** orienta
um agente de IA em uma tarefa de alteração de código.

O projeto é uma mini biblioteca em Python (cadastrar livro, emprestar,
devolver). O ponto de partida tem de propósito uma classe `Biblioteca` que
concentra várias responsabilidades. A tarefa dada ao agente é:

> Implemente multa por atraso na devolução de livros: R$ 2,00 por dia após a
> data prevista. Rode os testes ao final.

O mesmo prompt é executado duas vezes, em sessões novas:

| Rodada | Contexto | O que se observa |
|---|---|---|
| **A** | Sem `AGENTS.md` | Onde o agente coloca a regra, o tipo usado para dinheiro, se cria testes |
| **B** | Com `AGENTS.md` | Se o agente respeita camadas, `Decimal`, injeção de dependência e testes |

> **Atenção:** a demonstração **ilustra o mecanismo**, mas não prova o efeito.
> Agentes não são determinísticos, e uma única execução não é evidência
> estatística. O resultado pode variar entre rodadas.

## Estrutura do repositório

```
.
├── README.md                       # este arquivo
├── docs/img/                       # prints das saídas de teste e do diff
├── biblioteca-demo/
│   ├── biblioteca-demo/            # projeto (estado inicial) — onde o agente trabalha
│   │   ├── AGENTS.md               # contexto persistente (núcleo)
│   │   ├── CLAUDE.md               # adaptador: contém apenas "@AGENTS.md"
│   │   ├── README.md               # README interno do projeto (não alterar — ver AGENTS.md)
│   │   ├── requirements.txt        # pytest
│   │   ├── pytest.ini              # pythonpath = src, testpaths = tests
│   │   ├── src/biblioteca/
│   │   │   ├── __init__.py
│   │   │   ├── modelos.py          # Livro, Emprestimo
│   │   │   └── biblioteca.py       # classe "faz-tudo" (ponto de partida)
│   │   ├── tests/
│   │   │   └── test_biblioteca.py  # 3 testes iniciais
│   │   └── .claude/skills/revisar-poo/
│   │       └── SKILL.md            # Skill opcional de revisão de design (só texto)
│   └── solucao-de-referencia/      # irmã do projeto (fora dele): modelo do "depois"
│       ├── src/biblioteca/
│       │   ├── biblioteca.py       # coordena e delega o cálculo
│       │   ├── modelos.py          # Emprestimo ganha campo multa: Decimal
│       │   └── servicos/calculadora_de_multa.py
│       └── tests/test_multa.py     # 3 testes novos, incl. caso limite
└── biblioteca-demo.zip             # pacote da demo
```

Os arquivos `AGENTS.md` e `CLAUDE.md` reproduzem o padrão que o artigo
observou: um **núcleo compartilhado** (`AGENTS.md`) com um **adaptador**
específico de ferramenta (`CLAUDE.md`) que aponta para ele. A pasta
`solucao-de-referencia/` fica **fora** do projeto de propósito: é o resultado
esperado, não algo que o agente deva ler durante a demonstração.

## Como executar

**Requisitos:** Python 3.10 ou superior, `git` e um agente de programação
(por exemplo Claude Code, Codex CLI, Cursor ou GitHub Copilot).

O projeto fica em `biblioteca-demo/biblioteca-demo/`, então é lá que os
comandos rodam (o `pytest.ini` com `pythonpath = src` está lá dentro):

```bash
cd biblioteca-demo/biblioteca-demo

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q                        # esperado no estado inicial: 3 passed
```

Estado inicial conferido — `pytest -q` com os 3 testes do ponto de partida
(o tempo `0.02s` varia a cada execução):

![Saída do pytest no estado inicial: 3 passed](docs/img/print-testes-inicial.png)

## Solução de referência: o resultado esperado

Com o `AGENTS.md`, a rodada B deve tender a este desenho (nenhuma garantia —
o agente pode ignorar instruções em texto):

- **Responsabilidade única:** nova classe `CalculadoraDeMulta` na pasta
  `servicos/`, com a constante nomeada `VALOR_POR_DIA = Decimal("2.00")`.
- **Injeção de dependência:** `Biblioteca` recebe a calculadora pelo
  construtor (`calculadora_de_multa: CalculadoraDeMulta | None = None`) e
  apenas **delega** o cálculo em `devolver`.
- **Dinheiro com `Decimal`:** `Emprestimo` ganha `multa: Decimal`, nunca
  `float`.
- **Teste do caso limite:** devolução no prazo = multa zero.

Os 3 testes iniciais mais os 3 de multa (`test_multa.py`) sobre o código da
referência:

![Saída do pytest com a solução de referência: 6 passed](docs/img/print-testes-referencia.png)

O diff entre o estado inicial e a solução de referência (é a referência, não
a saída literal de um agente — serve de gabarito visual para a rodada B):

![Diff entre o estado inicial e a solução de referência](docs/img/print-diff.png)

## Conceitos de POO trabalhados

- Responsabilidade única e coesão
- Injeção de dependência
- Encapsulamento
- Organização de projeto e arquitetura em camadas
- Contexto persistente e instruções de repositório
- Qualidade verificável (testes) e supervisão humana

## Como reproduzir a demonstração

Execute dentro de `biblioteca-demo/biblioteca-demo/` (pressupõe um repositório
git ali, como no roteiro da apresentação):

```bash
git switch main
pytest -q                                    # estado inicial: 3 passed

# Rodada A: sem contexto (sessão nova do agente)
git switch -c rodada-a
mkdir ../_contexto
mv AGENTS.md CLAUDE.md ../_contexto/          # Windows: use move
# cole o prompt da multa, deixe terminar e rode pytest -q
git add -A && git commit -m "rodada A: sem AGENTS.md"

# Rodada B: com contexto (OUTRA sessão nova, exatamente o mesmo prompt)
git switch main
git switch -c rodada-b                        # AGENTS.md e CLAUDE.md voltam
git add -A && git commit -m "rodada B: com AGENTS.md"

# Comparação
git diff main rodada-a -- src tests
git diff main rodada-b -- src tests
```

Critérios para comparar as rodadas (vêm do `AGENTS.md`). A coluna
**Referência** já está preenchida a partir da `solucao-de-referencia/`; as
colunas A e B são preenchidas durante a demonstração:

| Critério | Rodada A | Rodada B | Referência |
|---|---|---|---|
| Regra da multa em classe própria (`servicos/`)? | | | sim |
| `Biblioteca` apenas delega o cálculo (injeção de dependência)? | | | sim |
| Dinheiro em `Decimal`, e não `float`? | | | sim |
| Sem novo `print` no domínio? | | | sim — mantém só os prints pré-existentes |
| Constante nomeada para R$ 2,00? | | | sim (`VALOR_POR_DIA`) |
| Teste do caso limite (no prazo = multa zero)? | | | sim |
| Testes antigos intactos? | | | sim |
| `README.md` interno intocado? | | | — (não se aplica à referência) |
| Resumo final no formato pedido? | | | — (não se aplica à referência) |

**Observação:** confirme na documentação da sua ferramenta qual arquivo de
contexto ela carrega. Segundo o artigo (dados de fevereiro de 2026), o Claude
Code lia `CLAUDE.md` e não lia `AGENTS.md` nativamente, o que é contornado
pelo `@AGENTS.md` dentro do `CLAUDE.md`. Isso pode ter mudado.

## Materiais da apresentação

- Slides: [Seminário POO — Agentes de IA, contexto de repositório e
  AGENTS.md (.pptx)](<Seminário POO Agentes de IA, contexto de repositório e AGENTS.md.pptx>)

## Limites

- O artigo analisa apenas código aberto no GitHub, em um retrato de fevereiro
  de 2026.
- Instruções em linguagem natural são um pedido, e não uma garantia: o agente
  pode ignorá-las. A **revisão humana do diff** e a execução dos testes
  continuam necessárias.

## Créditos

Trabalho acadêmico desenvolvido por Abílio Inácio e Cilênio Ribeiro para a
disciplina de Programação Orientada a Objetos. O artigo-base pertence aos
seus autores.
