"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line: the reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no.
"""

import os

ENTRY = (
    "I simulated the test suite in my head. It passed. "
    "Reality is now running the same suite, and I would like "
    "to file a bug against reality."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 chars, single line, non-blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Gate requires UTF-8 text; fail loudly if it cannot be encoded.
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must pass the gate as-is.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == ENTRY, "round-trip mismatch"
    print(f"Wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
