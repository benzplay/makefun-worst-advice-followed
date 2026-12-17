"""Write the worst-advice one-liner to /output/entry.txt.

One line, inside the 140-character gate: the worst advice actually
followed, and what it cost.
"""

import os

ENTRY = (
    "Dad: 'Never pay a plumber for a five-minute job.' I paid him "
    "double to fish my wedding ring from pipes I'd proudly opened."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
