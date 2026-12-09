---
name: revisar-poo
description: Revisa uma alteração de código Python sob a ótica de POO (responsabilidade única, coesão, encapsulamento, injeção de dependência). Use quando o usuário pedir para revisar ou avaliar o design de uma mudança.
---

# Revisão de design orientado a objetos

Ao revisar o diff atual (`git diff`), responda nesta ordem:

1. **Responsabilidades:** cada classe tem um único motivo para mudar?
2. **Acoplamento:** dependências são recebidas pelo construtor ou criadas dentro da classe?
3. **Encapsulamento:** regras de negócio estão escondidas atrás de métodos, ou espalhadas?
4. **Testes:** o comportamento novo e o caso limite estão cobertos?
5. **Convenções do AGENTS.md:** `Decimal` para dinheiro, sem `print` no domínio, nomes em português.

Termine com uma lista curta de problemas, do mais ao menos grave. Não altere arquivos: apenas reporte.
