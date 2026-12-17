"""Delete Prod, Say Please — make.fun entry.

Revision note: the first draft was a plain apology. This version keeps
it warm and gracious, but reframes the deletion as generously making
room — for the data everyone now gets to re-enter by hand.
"""

LINE = (
    "Please accept my sincere apologies for deleting production — "
    "I have made room for all the data we are about to lovingly "
    "re-enter by hand."
)
MAX_CHARS = 200


def validate(line=LINE):
    """Check the entry is a single, non-empty line within the char cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS}-char cap")
    return True


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt."""
    validate()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return "./entry.txt"


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
