# logos-module-template

Template para criar **módulos do logos-cli**: pacotes Python que registram
comandos `cli.command:<nome>` via CDI e são descobertos pelo comando `logos`.

## Como usar

1. No GitHub, clique em **Use this template** → **Create a new repository**
   (ou gere com cookiecutter, se preferir).
2. Renomeie o pacote: `src/logos_module_template/` → `src/logos_<meu_modulo>/`,
   `logos-module-template` → `logos-<meu-modulo>` no `pyproject.toml`,
   `TemplateModule` → `<MeuModulo>Module`, e as referências no `main.py` e nos testes.
3. Adicione seus comandos em `src/logos_<meu_modulo>/commands.py` e registre-os
   no módulo CDI em `src/logos_<meu_modulo>/__init__.py`.

## Estrutura

```
logos-module-template/
├── pyproject.toml                  # deps logos-cdi + logos-cli (index privado Gemfury)
├── main.py                         # expõe `app` (Application) — usado com LOGOS_APP_URL=main:app
├── src/logos_module_template/
│   ├── __init__.py                 # TemplateModule: registra cli.command:hello
│   └── commands.py                 # HelloCommand (exemplo de AbstractCommand)
├── tests/
│   ├── conftest.py
│   └── test_module.py              # testa registro e execução do comando
└── .github/workflows/ci.yml        # test (push/PR) + publish no Gemfury (tags v*)
```

## Desenvolvendo

```bash
uv sync --dev        # instala logos-cdi e logos-cli do index privado do Fury
uv run pytest -q     # roda os testes
logos hello --name Elielton   # LOGOS_APP_URL=main:app por padrão neste repo
```

> O index `https://pypi.fury.io/logosophy/` é privado: configure
> `UV_INDEX_FURY_USERNAME=<token>` (senha vazia) ou um `~/.netrc` com
> `machine pypi.fury.io`.

## Adicionando um comando

```python
from argparse import ArgumentParser

from logos_cli.abstract import AbstractCommand


class PingCommand(AbstractCommand):

    def define_arguments(self, argument_parser: ArgumentParser) -> None:
        argument_parser.add_argument('--target', default='pong')
        super().define_arguments(argument_parser)

    def execute(self) -> None:
        print(f'ping:{self.arguments.target}')
```

e registre no módulo:

```python
'cli.command:ping': Service('logos_<meu_modulo>.commands.PingCommand', {}),
```

## Publicando

O CI publica no Gemfury (`push.fury.io/logosophy/`) ao pushar uma tag `v*`
(ex.: `git tag v0.1.0 && git push origin v0.1.0`) usando o secret `FURY_TOKEN`.
