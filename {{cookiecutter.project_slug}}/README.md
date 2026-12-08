# {{ cookiecutter.project_slug }}

{{ cookiecutter.project_description }}

Gerado a partir de [logos-module-template](https://github.com/logosophy/logos-module-template).

## Estrutura

```
{{ cookiecutter.project_slug }}/
├── pyproject.toml                  # deps logos-cdi + logos-cli (index privado Gemfury)
├── main.py                         # expõe `app` (Application) — LOGOS_APP_URL=main:app
├── AGENTS.md                       # contexto para agentes de IA
├── .devcontainer/                  # VS Code: uv, Python 3.14, extensões, CLI fury
├── src/{{ cookiecutter.package_name }}/
│   ├── __init__.py                 # {{ cookiecutter.module_class }}: registra cli.command:hello
│   └── commands.py                 # HelloCommand (exemplo de AbstractCommand)
├── tests/
│   ├── conftest.py
│   └── test_module.py              # testa registro e execução do comando
└── .github/workflows/ci.yml        # test (push/PR) + publish no Gemfury (tags v*)
```

## Desenvolvendo

```bash
uv lock              # gera o uv.lock (index privado do Fury)
uv sync --dev
uv run pytest -q
uv run logos hello --name Elielton
```

> O index `https://pypi.fury.io/logosophy/` é privado: configure
> `UV_INDEX_FURY_USERNAME=logosophy` e `UV_INDEX_FURY_PASSWORD=<token>`.
> No devcontainer isso é automático: exporte `FURY_READ_TOKEN` na máquina
> host antes de abrir o container.

## Adicionando um comando

Crie a classe em `src/{{ cookiecutter.package_name }}/commands.py` estendendo
`logos_cli.abstract.AbstractCommand` e registre no módulo em
`src/{{ cookiecutter.package_name }}/__init__.py`:

```python
'cli.command:ping': Service('{{ cookiecutter.package_name }}.commands.PingCommand', {}),
```

## Skills

- Skills **deste módulo** ficam em `src/{{ cookiecutter.package_name }}/skills/<slug>/SKILL.md`
  (commitidas, empacotadas no wheel).
- Para usar no projeto: `logos collect:skills` copia as skills dos módulos da
  aplicação e do `logos-cdi` para `.agents/skills/<slug>/` — caminho padrão aberto
  (agentskills.io), descoberto automaticamente, **sem config**. As coletadas não
  são commitadas (`.agents/skills/` no `.gitignore`).

## Publicando

O CI publica no Gemfury ao pushar uma tag `v*`
(`git tag v0.1.0 && git push origin v0.1.0`), usando o secret `FURY_TOKEN`.
O job `test` usa o secret `FURY_READ_TOKEN` para ler o index privado.
