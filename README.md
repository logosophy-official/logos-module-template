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
| `project_slug` | `logos-meu-modulo` | Nome do repositório/pacote (hífens) |
| `package_name` | derivado do slug | Pacote importável (`src/<package_name>/`) |
| `module_class` | derivado do slug | Classe do módulo CDI (ex.: `LogosMeuModuloModule`) |
| `project_description` | texto padrão | Descrição no `pyproject.toml` e README |
| `version` | `0.1.0` | Versão inicial do pacote |

## O que o projeto gerado traz

- `pyproject.toml` com `logos-cdi` + `logos-cli` do index privado Gemfury
  (`pypi.fury.io/logosophy/`) e build `uv_build`
- módulo CDI de exemplo registrando `cli.command:hello`
- `main.py` expondo a `Application` (`LOGOS_APP_URL=main:app`)
- testes pytest de registro/execução do comando
- CI em GitHub Actions: `test` (push/PR, usa `FURY_READ_TOKEN`) e
  `publish` no Gemfury em tags `v*` (usa `FURY_TOKEN`)

O CI deste template valida que a geração produz um projeto que passa nos
testes (`uv lock` + `uv sync` + `pytest` no projeto gerado).
