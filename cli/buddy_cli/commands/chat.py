import httpx
import typer
from buddy_cli.client import BuddyClient


def chat():
    client = BuddyClient(timeout=120.0)

    typer.secho("Buddy is ready! Type /exit to leave.\n", fg=typer.colors.GREEN)

    try:
        while True:
            text = typer.prompt("You")

            if text.strip().lower() in {"/exit", "/quit"}:
                typer.secho("Leaving chat....")
                break

            if not text.strip():
                continue

            try:
                response = client.post(
                    "/chat",
                    {"text": text},
                    authenticated=True,
                )

                response.raise_for_status()
                data = response.json()

                typer.secho("\nBuddy: ", fg=typer.colors.GREEN, nl=False)
                typer.echo(data["text"])
                typer.echo()

            except httpx.HTTPStatusError as exc:
                typer.secho(
                    f"Request failed ({exc.response.status_code}){exc.response.text}",
                    fg=typer.colors.RED,
                )
            except httpx.RequestError as exc:
                typer.secho(
                    f"Could not reach Buddy: {exc}",
                    fg=typer.colors.RED,
                )
    except (KeyboardInterrupt, EOFError):
        typer.echo("\nLeaving chat...")

    finally:
        client.close()
