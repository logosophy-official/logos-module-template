# logos-module-template

Template [cookiecutter](https://cookiecutter.readthedocs.io/) para criar
**módulos do logos-cli**: pacotes Python que registram comandos
`cli.command:<nome>` via CDI e são descobertos pelo comando `logos`.

## Uso

```bash
uvx cookiecutter gh:logosophy/logos-module-template
# responde o project_slug (ex.: logos-meu-modulo); package_name e module_class
# são derivados automaticamente
```

Ou interativo apontando pro clone local:

```bash
git clone https://github.com/logosophy/logos-module-template
uvx cookiecutter logos-module-template
```

## Variáveis

| Variável | Default | Descrição |
|----------|---------|-----------|
| `project_slug` | `logos-meu-modulo` | Nome do repositório e do `name` no `pyproject.toml` — **kebab-case** (`^[a-z][a-z0-9]*(-[a-z0-9]+)*$`) |
| `package_name` | derivado do slug | Pacote importável (`src/<package_name>/`) — **snake_case** (`^[a-z][a-z0-9]*(_[a-z0-9]+)*$`) |
| `module_class` | derivado do slug | Classe do módulo CDI — **CamelCase** (`^[A-Z][a-zA-Z0-9]*$`, ex.: `MeuModuloModule`; o prefixo `logos-` do slug é removido, como em `CLIModule`) |
| `project_description` | texto padrão | Descrição no `pyproject.toml` e README |
| `version` | `0.1.0` | Versão inicial do pacote |

Os nomes são validados pelo hook `hooks/pre_gen_project.py`: se `project_slug`
não for kebab-case ou `package_name` não for snake_case, a geração aborta com
erro e nada é criado.

## O que o projeto gerado traz

- `pyproject.toml` com `logos-cdi` + `logos-cli` do index privado Gemfury
  (`pypi.fury.io/logosophy/`) e build `uv_build`
- módulo CDI de exemplo registrando `cli.command:hello`
- `main.py` expondo a `Application` (`LOGOS_APP_URL=main:app`)
- testes pytest de registro/execução do comando
- `AGENTS.md` com contexto para agentes de IA (arquitetura do logos,
  convenções de nomes, como adicionar comandos, comandos uv e publicação)
- CI em GitHub Actions: `test` (push/PR, usa `FURY_READ_TOKEN`) e
  `publish` no Gemfury em tags `v*` (usa `FURY_TOKEN`)
- `.devcontainer/` (VS Code): uv + Python 3.14 via feature oficial do uv,
  extensões Python e Mistral Vibe, CLI do Gemfury (`fury`) instalado no
  post-create, e tokens Gemfury injetados das envs locais `FURY_READ_TOKEN`
  e `FURY_TOKEN` (nunca commitados)

O CI deste template valida que a geração produz um projeto que passa nos
testes (`uv lock` + `uv sync` + `pytest` no projeto gerado).
