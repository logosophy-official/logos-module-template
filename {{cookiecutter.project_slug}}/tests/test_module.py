import os
import subprocess
import sys

from logos_cdi.application import Application

from logos_cli import CLIModule
from logos_cli.delegator import DelegatorCommand
from {{ cookiecutter.package_name }} import {{ cookiecutter.module_class }}
from {{ cookiecutter.package_name }}.commands import HelloCommand


def make_app():
    return Application(modules=[CLIModule(), {{ cookiecutter.module_class }}()])


def test_module_registers_hello_command():
    app = make_app()
    delegator = app.get('cli.command')
    assert isinstance(delegator, DelegatorCommand)
    assert isinstance(delegator.commands.get('hello'), HelloCommand)


def test_hello_command_default_name(capsys, monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['logos', 'hello'])
    make_app().get('cli.command').execute()
    assert capsys.readouterr().out.strip() == 'Hello, Anonymous'


def test_hello_command_custom_name(capsys, monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['logos', 'hello', '--name', 'Elielton'])
    make_app().get('cli.command').execute()
    assert capsys.readouterr().out.strip() == 'Hello, Elielton'


def test_hello_command_end_to_end():
    code = (
        "import sys; sys.argv = ['logos', 'hello', '--name', 'Elielton']; "
        'from logos_cli.management import main; main()'
    )
    env = {**os.environ, 'LOGOS_APP_URL': 'main:app', 'PYTHONPATH': 'src'}
    result = subprocess.run(
        [sys.executable, '-c', code], capture_output=True, text=True, env=env
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == 'Hello, Elielton'
