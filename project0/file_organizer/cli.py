import typer
from pathlib import Path

from file_organizer.config import WATCH_FOLDER
from file_organizer.logger import setup_logger
from file_organizer.database import init_db
app = typer.Typer(help="📁 Smart File Organizer CLI")



@app.callback()
def main():
    """
    Welcome to the Smart File Organizer CLI! Use the commands below to manage your files.
    """
    init_db()  # Ensure database is initialized before any command runs
    # setup_logger()  # Initialize logger for all commands


@app.command()
def watch():
    """
    Start real-time file monitoring
    """
    setup_logger()
    from file_organizer.watcher import start_watching
    typer.echo("👋 Welcome to the Smart File Organizer CLI! Use --help for available commands")
    typer.echo(f"👀 Watching folder: {WATCH_FOLDER}")
    start_watching(WATCH_FOLDER)


@app.command()
def run():
    """
    Run one-time organization (no watcher)
    """
    setup_logger()
    from file_organizer.organizer import organize_all
    typer.echo("👋 Welcome to the Smart File Organizer CLI! Use --help for available commands")
    typer.echo("🚀 Running one-time organization...")

    organize_all()

    typer.echo("✅ Done.")


@app.command()
def classify(file: str):
    """
    Classify a single file
    """
    from file_organizer.organizer import classify_file

    path = Path(file)

    if not path.exists():
        typer.echo("❌ File not found.")
        raise typer.Exit()

    result = classify_file(path)
    typer.echo(f"🧠 Classification: {result}")


@app.command()
def search(category: str):
    """
    🔍 Search files by category (from database)
    """
    from file_organizer.database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT filename, new_path FROM files WHERE category = ?",
        (category,)
    )

    results = cursor.fetchall()

    if not results:
        typer.echo(f"⚠️ No files found for category: {category}")
    else:
        typer.echo(f"📂 Results for '{category}':\n")

        for filename, path in results:
            typer.echo(f"📄 {filename} → {path}")

    conn.close()


@app.command()
def stats():
    """
    📊 Show number of files per category
    """
    from file_organizer.database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT category, COUNT(*) FROM files GROUP BY category"
    )

    results = cursor.fetchall()

    if not results:
        typer.echo("⚠️ No data available.")
    else:
        typer.echo("📊 File Distribution:\n")

        for category, count in results:
            typer.echo(f"{category}: {count}")

    conn.close()


if __name__ == "__main__":
    app()