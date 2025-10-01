"""Console script for django_govbr_theme."""

import typer
from rich.console import Console

from django_govbr_theme import utils

app = typer.Typer()
console = Console()


@app.command()
def main():
    """Console script for django_govbr_theme."""
    console.print("Replace this message by putting your code into django_govbr_theme.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
