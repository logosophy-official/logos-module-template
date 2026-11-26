from logos_cdi.application import Application

from logos_cli import CLIModule
from logos_module_template import TemplateModule

app = Application(
    modules=[
        CLIModule(),
        TemplateModule(),
    ]
)
