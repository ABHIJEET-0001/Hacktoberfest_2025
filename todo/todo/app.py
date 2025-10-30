# todo/app.py
from pathlib import Path
import json
import typer
from .storage import Storage

app = typer.Typer()
storage = Storage(Path("todos.json"))

@app.command()
def add(task: str):
    """Add a task."""
    storage.add_task(task)
    typer.echo(f"Added: {task}")

@app.command()
def list():
    """List tasks."""
    tasks = storage.get_tasks()
    if not tasks:
        typer.echo("No tasks.")
        raise typer.Exit()
    for i, t in enumerate(tasks, 1):
        typer.echo(f"{i}. {t}")

@app.command()
def remove(index: int):
    """Remove task by 1-based index."""
    try:
        removed = storage.remove_task(index-1)
        typer.echo(f"Removed: {removed}")
    except IndexError:
        typer.echo("Invalid index.")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
