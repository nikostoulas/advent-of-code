import sys
from pathlib import Path


def input_file(file) -> Path:
    current_file = Path(file).resolve()
    return (
        current_file.parents[2]
        / ".data"
        / current_file.parent.name
        / f"{current_file.stem}.txt"
    )


def read_input(caller_file: str | Path, sample: str | None = None) -> str:
    """Return sample text when --sample is passed, else the real input file."""
    if sample is not None and "--sample" in sys.argv:
        return sample
    return input_file(caller_file).read_text()
