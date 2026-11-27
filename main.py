"""Write the entry for Invent a Word We Need.

The program writes one invented word with a one-line definition to
/output/entry.txt, with no trailing newline.
"""

import os

ENTRY = (
    "evenback (n.): the quiet joy when canceled plans give your "
    "evening back to you."
)


def validate(entry):
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.strip() != entry or not entry.strip():
        raise ValueError("entry must not have stray whitespace")
    if "  " in entry:
        raise ValueError("entry must not have double spaces")
    if chr(0x2014) in entry:
        raise ValueError("entry must not contain an em dash")
    if "\t" in entry:
        raise ValueError("entry must not contain tabs")
    # The brief asks for one invented word with a one-line
    # definition, so the text must open with the word and its
    # part of speech, then close as a single sentence.
    if not entry.startswith("evenback (n.): "):
        raise ValueError("entry must open with the word and part of speech")
    if not entry.endswith(".") or entry.count(".") != 2:
        raise ValueError("entry must be one definition sentence")
    # The gate counts characters in UTF-8 text, so confirm the
    # entry encodes cleanly and round-trips before it is written.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")


def main():
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written entry does not match the entry text")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise ValueError("written entry must not end with a newline")


if __name__ == "__main__":
    main()
