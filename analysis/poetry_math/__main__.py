"""Module entrypoint for `python3 -m analysis.poetry_math`."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
