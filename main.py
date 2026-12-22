#!/usr/bin/env python3
"""Write a one-sentence funny excuse for leaving someone on read."""

from pathlib import Path

ENTRY = (
    "Sorry, I replied in my head so confidently that my thumbs "
    "assumed the job was already done and clocked out."
)


def validate(entry: str) -> None:
    if not entry or "\n" in entry:
        raise ValueError("Entry must be exactly one line.")
    if len(entry) > 170:
        raise ValueError(f"Entry is {len(entry)} characters; maximum is 170.")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("Entry must be exactly one sentence.")


def write_entry(entry: str) -> Path:
    for output in (
        Path("/output/entry.txt"),
        Path(__file__).resolve().parent / "output" / "entry.txt",
    ):
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(entry + "\n", encoding="utf-8")
            return output
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or the local fallback.")


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
