import re
import sys

slug = {{ cookiecutter.project_slug | tojson }}
package = {{ cookiecutter.package_name | tojson }}
module = {{ cookiecutter.module_class | tojson }}

SLUG_RE = re.compile(r'[a-z][a-z0-9]*(-[a-z0-9]+)*')
PACKAGE_RE = re.compile(r'[a-z][a-z0-9]*(_[a-z0-9]+)*')
MODULE_RE = re.compile(r'[A-Z][a-zA-Z0-9]*')

if not SLUG_RE.fullmatch(slug):
    sys.exit(
        f"project_slug invalido: {slug!r}. Use kebab-case (ex.: logos-meu-modulo): "
        "minusculas, numeros e hifens, sem espacos nem underscores. "
        "Esse valor vira o 'name' no pyproject.toml e o nome do repositorio."
    )

if not PACKAGE_RE.fullmatch(package):
    sys.exit(
        f"package_name invalido: {package!r}. Use snake_case (ex.: logos_meu_modulo): "
        "minusculas, numeros e underscores. "
        "Esse valor vira a pasta do pacote em src/."
    )

if not MODULE_RE.fullmatch(module):
    sys.exit(
        f"module_class invalido: {module!r}. Use CamelCase (ex.: LogosMeuModuloModule): "
        "primeira letra maiuscula, letras e numeros, sem underscores. "
        "Esse valor vira o nome da classe do modulo CDI."
    )
