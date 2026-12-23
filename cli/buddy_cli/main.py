import typer

from buddy_cli.commands import auth, chat, device

app = typer.Typer(
    name="buddy",
    help="your personal AI assistant.",
)

app.add_typer(auth.app, name="auth")
app.add_typer(device.app, name="device")

app.command()(chat.chat)

if __name__ == "__main__":
    app()
