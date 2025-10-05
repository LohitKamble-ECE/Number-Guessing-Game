# Number Guessing Game

A small, interactive command-line number guessing game written in Python.

The program chooses a secret integer within a range and the player must guess it
within a limited number of attempts. The attempt limit is calculated using a
binary-search heuristic so an optimal guessing strategy will find the number
within the allotted tries.

## Quick overview

- CLI implemented with `typer`.
- Configurable inclusive lower and upper bounds via CLI options.
- Input validation and friendly prompts.
- Colored success/failure messages in compatible terminals.

## Requirements

- Python version: >= 3.13 (see `pyproject.toml`)
- `typer` - the command line helper tool-kit.

## Running the game

Default bounds (0..100):

```bash
python main.py
```

Specify bounds:

```bash
python main.py --lower 1 --upper 50
python main.py -l 10 -u 20
```

Show CLI help:

```bash
python main.py --help
```

## Design notes

- Maximum attempts are calculated with `ceil(log2(range_size))` to match the
	number of guesses required by a perfect binary-search strategy.
- Input is validated: non-integer entries and out-of-range guesses are rejected
	with friendly messages and re-prompts.

## License

MIT
