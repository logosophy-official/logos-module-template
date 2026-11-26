from logos_cdi.application import Application

from logos_cli import CLIModule
from {{ cookiecutter.package_name }} import {{ cookiecutter.module_class }}

app = Application(
    modules=[
        CLIModule(),
        {{ cookiecutter.module_class }}(),
    ]
)
