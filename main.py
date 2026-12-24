"""Empty Mug, 3 PM: One Text, 160 Characters.

Writes a single text message from an empty desk mug begging its
owner for an afternoon refill to /output/entry.txt. The text is
fixed, so every run produces exactly the same output.
"""

import os

TEXT = (
    "hey. remember me? your mug. last filled at 9am. "
    "i've watched you refill your water bottle twice. twice. "
    "i'm not mad. i'm just dry. refill? please?"
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
