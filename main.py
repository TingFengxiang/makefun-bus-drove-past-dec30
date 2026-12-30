"""Write and display the bus driver's one-sentence excuse."""

import sys
from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")

EXCUSE = "Sorry, I saw you waving, but the lady in the red scarf had just pulled the cord twice, my schedule was already nine minutes late, and stopping would have meant admitting my brakes squeal louder than the bell."


def encode_entry(line: str) -> bytes:
    """Terminate the sentence with a single LF before encoding it."""
    if "\n" in line or "\r" in line:
        raise ValueError("The excuse must fit on one line")
    return (line + "\n").encode("utf-8")


def write_entry(path: Path, data: bytes) -> None:
    """Create the output directory and replace any prior entry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def main() -> None:
    """Display the excuse after saving it successfully."""
    data = encode_entry(EXCUSE)
    write_entry(ENTRY_PATH, data)
    sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
