"""One-word Wi-Fi entry for make.fun.

Writes the judged single word to /output/entry.txt (or ./output/entry.txt
when /output is not writable), with no trailing newline.
"""

import os


WORD = "gaslighting"


def pick_output_path() -> str:
    """Prefer the platform output directory, fall back to a local one."""
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        directory = os.path.dirname(candidate)
        try:
            os.makedirs(directory, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "output/entry.txt"


def main() -> None:
    # The competition asks for exactly one word: no spaces, no newline.
    assert WORD and " " not in WORD and "\n" not in WORD, "entry must be a single word"
    path = pick_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    print(f"Wrote {WORD!r} to {path}")


if __name__ == "__main__":
    main()
