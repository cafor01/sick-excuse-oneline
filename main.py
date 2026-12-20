"""Write a single validated sick-day excuse for make.fun."""

import os
from pathlib import Path

EXCUSE = (
    "I can't come in. My back's out and my toddler is drawing a chalk outline around me. "
    "The dog looks like he needs a lawyer."
)


def validate(line: str) -> None:
    """Reject text that violates the one-line, 160-character contract."""
    if not line.strip():
        raise ValueError("The excuse must not be empty or whitespace-only.")
    if line.splitlines() != [line]:
        raise ValueError("The excuse must be exactly one line without a newline.")
    if len(line) > 160:
        raise ValueError("The excuse must be at most 160 characters.")
    line.encode("utf-8")


def main() -> None:
    validate(EXCUSE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((EXCUSE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
