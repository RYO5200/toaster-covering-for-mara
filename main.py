"""Covering for Mara: the toaster's excuse, written to /output/entry.txt."""

import os

# Revised after testing: "stayed down" is the lever's own language, and
# moving 7:03 into the second sentence keeps the habit setup clean before
# the perfume reveal lands as the final word.
LINE = (
    "You shoved me down twice, same as every morning Mara stays over. "
    "At 7:03 I stayed down until the smoke covered her perfume."
)


def main() -> None:
    # Gate self-check: UTF-8, 1-160 characters, not only whitespace,
    # and a single line as the brief asks.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    LINE.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
