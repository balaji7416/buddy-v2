import typer

app = typer.Typer()
from buddy_cli.client import BuddyClient
from buddy_cli.storage import delete_user_token, get_user_token, save_user_token


@app.command()
def register():
    """create a new buddy accound"""
    name = typer.prompt("Name")
    email = typer.prompt("Email")
    password = typer.prompt(
        "Password",
        hide_input=True,
        confirmation_prompt=True,
    )

    client = BuddyClient()

    try:
        response = client.post(
            "/auth/register", {"name": name, "email": email, "password": password}
        )

        if response.status_code == 201:
            data = response.json()
            save_user_token(data["access_token"])

            typer.secho(
                f"Accound created successfully! Welcome, {data['user']['name']}.",
                fg=typer.colors.GREEN,
            )
        else:
            typer.secho(
                f"Registration failed: {response.text}",
                fg=typer.colors.RED,
            )
    except Exception as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED)

    finally:
        client.close()


@app.command()
def login():
    """Log into your buddy account"""
    email = typer.prompt("email")
    password = typer.prompt(
        "password",
        hide_input=True,
    )

    client = BuddyClient()

    try:
        response = client.post(
            "/auth/login",
            {
                "email": email,
                "password": password,
            },
        )

        if response.status_code == 200:
            data = response.json()
            save_user_token(data["access_token"])
            typer.secho(
                f"Login success! Welcome, {data['user']['name']}",
                fg=typer.colors.GREEN,
            )
        else:
            typer.secho(
                f"Login failed: {response.text}",
                fg=typer.colors.RED,
            )
    except Exception as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED)

    finally:
        client.close()


@app.command()
def logout():
    """Log out of your buddy acount"""

    if get_user_token() is None:
        typer.echo("You are not logged in.")
        return

    delete_user_token()

    typer.secho(
        "Logged out successfully!",
        fg=typer.colors.GREEN,
    )
