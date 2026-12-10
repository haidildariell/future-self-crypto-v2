"""Letter to my future self: one crypto lesson, kept short."""

import os

LINES = [
    "Dear future me,",
    "Tuesday, 7:40 p.m., Mom's lasagna going cold, I held my phone "
    "under the tablecloth, watching 0.4 ETH tick down. I missed Dad's toast.",
    "It cost the whole evening, and some trust from the people across the table.",
    "The screen never offered me anything the dinner was offering.",
    "So leave the phone by the coat rack. The number can wait until morning.",
    "The phone was never the thing I was holding. The table was.",
]

LETTER = "\n".join(LINES)


def write_entry(text):
    """Write the letter to /output, falling back to ./output."""
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    assert 1 <= len(LETTER) <= 500, len(LETTER)
    path = write_entry(LETTER)
    print(LETTER)
    print(f"\n[{len(LETTER)} characters -> {path}]")


if __name__ == "__main__":
    main()
