import typer
from buddy_cli.client import BuddyClient
from buddy_cli.storage import store_device_credentials, store_device_id

app = typer.Typer()


@app.command("register")
def register_device():
    """Register this machine with Buddy."""

    name = typer.prompt("Device name", default="My Windows PC")

    client = BuddyClient()

    try:
        response = client.post(
            "/devices/register",
            {
                "name": name,
                "platform": "windows",
            },
            authenticated=True,
        )

        if response.is_success:
            data = response.json()

            device_id = data["id"]
            credential = data["credential"]

            store_device_id(device_id)
            store_device_credentials(device_id, credential)

            typer.secho(
                f"Device '{data['name']}' registered successfully!",
                fg=typer.colors.GREEN,
            )

            typer.echo(f"Device ID: {device_id}")
        else:
            typer.secho(
                f"Device Registration failed. {response.text}",
                fg=typer.colors.RED,
            )
    except Exception as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED)

    finally:
        client.close()
