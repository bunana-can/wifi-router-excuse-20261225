"""WARNING: 214 dropped calls logged — the router files its excuse.

Writes one plain-text line to /output/entry.txt. Stdlib only.
"""
import os

ENTRY = (
    "Sorry I dropped your call at minute 47: you said 'per my last "
    "email' three times, and even my blinking light needed a break."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160  # gate limit
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
