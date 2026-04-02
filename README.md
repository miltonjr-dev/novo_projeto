# novo_projeto

Estrutura inicial para criacao de agentes do sistema em Python.

## O que foi criado

- `agentes/base.py`: contrato base (`AgentResponse`) e registro de agentes (`AgentRegistry`).
- `agentes/implementacoes.py`: agentes prontos:
  - `echo`: retorna a mesma mensagem recebida.
  - `resumo`: gera resumo simples por limite de palavras.
  - `sentimento`: classifica texto em `positivo`, `negativo` ou `neutro`.
- `agentes/fabrica.py`: funcao `criar_registro_padrao()` para registrar os agentes padrao.
- `tests/test_agentes.py`: testes unitarios.

## Uso rapido

```python
from agentes import criar_registro_padrao

registry = criar_registro_padrao()
print(registry.list_names())  # ['echo', 'resumo', 'sentimento']

resposta = registry.dispatch("echo", "ola")
print(resposta.message)  # ola
```

## Rodando testes

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```
