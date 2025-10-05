import math
import random

import typer

app = typer.Typer(help="A small interactive number-guessing game.")


def pick_secret_number(lower: int, upper: int) -> int:
    """
    Return a random integer N such that lower <= N <= upper.
    """
    return random.randint(lower, upper)


def calculate_max_attempts(lower: int, upper: int) -> int:
    """
    Return a recommended maximum number of attempts.

    It returns ceil(log2(upper - lower + 1))) so a player using binary search
    would be guaranteed to find the number within this many guesses.

    Always returns at least 1.
    """
    range_size = upper - lower + 1
    if range_size <= 1:
        return 1
    return max(1, math.ceil(math.log2(range_size)))


def prompt_for_int(prompt: str, min_value: int, max_value: int) -> int:
    """
    Prompt the user until they enter a valid integer within [min_value, max_value].
    """
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            typer.echo("Please enter a valid integer.")
            continue
        if value < min_value or value > max_value:
            typer.echo(f"Enter a number between {min_value} and {max_value}.")
            continue
        return value


@app.command()
def guess(
    lower: int = typer.Option(0, "--lower", "-l", help="Lower bound (inclusive)."),
    upper: int = typer.Option(100, "--upper", "-u", help="Upper bound (inclusive)."),
):
    """
    Start an interactive guessing game.

    The game chooses a secret number between `lower` and `upper` (inclusive).
    The player has a limited number of attempts; the limit is printed before
    the first guess.
    """
    if lower > upper:
        raise typer.BadParameter("lower must be less than or equal to upper")

    secret = pick_secret_number(lower, upper)
    max_attempts = calculate_max_attempts(lower, upper)

    typer.echo(f"I'm thinking of a number between {lower} and {upper}.")
    typer.echo(f"You have {max_attempts} attempts to guess it. Good luck!")

    for attempt in range(1, max_attempts + 1):
        prompt = f"Attempt {attempt}/{max_attempts} - your guess: "
        player_guess = prompt_for_int(prompt, lower, upper)

        if player_guess == secret:
            typer.secho(
                f"Congratulations! You guessed the number {secret} in {attempt} attempt(s).",
                fg=typer.colors.GREEN,
            )
            return
        if player_guess < secret:
            typer.echo("Too low. Try again.")
        else:
            typer.echo("Too high. Try again.")

    typer.secho(
        f"Out of attempts! The correct number was {secret}. Better luck next time.",
        fg=typer.colors.RED,
    )


if __name__ == "__main__":
    app()
