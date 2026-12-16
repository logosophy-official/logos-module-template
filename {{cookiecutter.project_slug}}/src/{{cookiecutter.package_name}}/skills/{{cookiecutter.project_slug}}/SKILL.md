---
name: {{ cookiecutter.project_slug }}
description: Skill do módulo {{ cookiecutter.project_slug }} — {{ cookiecutter.project_description }}. Carregada no projeto via `logos collect:skills`.
---

# {{ cookiecutter.project_slug }}

{{ cookiecutter.project_description }}

Este módulo registra comandos `cli.command:*` via CDI. A classe do módulo é
`{{ cookiecutter.module_class }}` em `src/{{ cookiecutter.package_name }}/__init__.py`;
os comandos ficam em `src/{{ cookiecutter.package_name }}/commands.py`.

## Convenções deste módulo

- Adicione comandos estendendo `logos_cli.abstract.AbstractCommand`
  (`define_arguments` + `execute`) e registre-os no módulo com
  `Service('{{ cookiecutter.package_name }}.commands.<Classe>', {})`.
- Rode os testes com `uv run pytest -q`.
- Publique no Gemfury com uma tag `v*` (CI faz `fury push --public`).
