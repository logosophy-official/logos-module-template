# AGENTS.md — {{ cookiecutter.project_slug }}

{{ cookiecutter.project_description }}

Gerado a partir de `logosophy/logos-module-template` (cookiecutter). Leia este
arquivo antes de alterar o projeto.

## Como o logos funciona

- O pacote `logos-cli` é o **motor**: o entry point `logos`
  (`logos_cli.management:main`) carrega a aplicação apontada por
  `LOGOS_APP_URL` (formato `modulo:variavel`, padrão `main:app`) e executa
  `app.get('cli.command').execute()`.
- Comandos são recursos CDI no formato `cli.command:<nome>`, descobertos por
  um `Group(r'^cli\\.command\\:(?P<name>.*)')` no `DelegatorCommand`.
- Cada comando estende `logos_cli.abstract.AbstractCommand`:
  `define_arguments(parser)` + `execute()` abstrato.
- Este pacote é um **módulo**: a classe `{{ cookiecutter.module_class }}`
  (em `src/{{ cookiecutter.package_name }}/__init__.py`) registra os comandos
  no container CDI via `Service('<pacote>.commands.<Classe>', {})`.
- `main.py` na raiz expõe `app = Application(modules=[CLIModule(), {{ cookiecutter.module_class }}()])`
  para testes locais com `LOGOS_APP_URL=main:app`.

## Convenções

- `name` no `pyproject.toml` em **kebab-case** (`{{ cookiecutter.project_slug }}`);
  pacote importável em `src/` em **snake_case** (`{{ cookiecutter.package_name }}`).
- Python >= 3.14, gerenciado com `uv` (build backend `uv_build`).
- Dependências `logos-cdi` e `logos-cli` vêm do index privado Gemfury
  `https://pypi.fury.io/logosophy/` — autenticar com
  `UV_INDEX_FURY_USERNAME=<token>` e senha vazia (ou `~/.netrc` com
  `machine pypi.fury.io`).

## Comandos úteis

```bash
uv lock && uv sync --dev     # instala deps (precisa do token do Fury)
uv run pytest -q             # testes
uv run logos hello --name X  # roda o comando de exemplo (usa main.py)
```

## Como adicionar um comando

1. Crie a classe em `src/{{ cookiecutter.package_name }}/commands.py`
   estendendo `logos_cli.abstract.AbstractCommand`
   (`define_arguments` + `execute`).
2. Registre no módulo em `src/{{ cookiecutter.package_name }}/__init__.py`:
   `'cli.command:<nome>': Service('{{ cookiecutter.package_name }}.commands.<Classe>', {})`.
3. Adicione teste em `tests/test_module.py` montando
   `Application(modules=[CLIModule(), {{ cookiecutter.module_class }}()])`.

## Publicação

CI em `.github/workflows/ci.yml`: `test` em push/PR (usa secret
`FURY_READ_TOKEN`); `publish` em tags `v*` (usa secret `FURY_TOKEN`,
`fury push` para `push.fury.io/logosophy/`). Para publicar:
`git tag v0.1.0 && git push origin v0.1.0`.
