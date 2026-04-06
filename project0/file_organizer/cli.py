import typer
from pathlib import Path

from file_organizer.config import WATCH_FOLDER
from file_organizer.logger import setup_logger

app = typer.Typer()


@app.command()
def watch():
    """
    Start real-time file monitoring
    """
    setup_logger()
    from file_organizer.watcher import start_watching

    typer.echo(f"Watching folder: {WATCH_FOLDER}")
    start_watching(WATCH_FOLDER)


@app.command()
def run():
    """
    Run one-time organization (no watcher)
    """
    setup_logger()
    from file_organizer.organizer import organize_file

    typer.echo("Running one-time organization...")

    for file in Path(WATCH_FOLDER).iterdir():
        if file.is_file():
            organize_file(file)

    typer.echo("Done.")


@app.command()
def classify(file: str):
    """
    Classify a single file
    """
    from file_organizer.classifier import classify_file

    path = Path(file)

    if not path.exists():
        typer.echo("File not found.")
        raise typer.Exit()

    result = classify_file(path)
    typer.echo(f"Classification: {result}")


if __name__ == "__main__":
    app()