"""Console script for mlflow_srv_tests."""

import typer
from rich.console import Console

from mlflow_srv_tests import utils

app = typer.Typer()
console = Console()


@app.command()
def main() -> None:
    """Console script for mlflow_srv_tests."""
    console.print("Replace this message by putting your code into mlflow_srv_tests.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
