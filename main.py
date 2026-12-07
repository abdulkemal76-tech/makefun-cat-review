"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
Entry: one line, at most 120 characters, covering the food service, the
closed doors, the laptop that is now a bed, and the 3am zoomies policy.
"""

import os

ENTRY = (
    "Food late, doors shut, laptop mine at 38° — "
    "yet at 3:12 a.m. he opens the door like it was his idea: four stars."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
