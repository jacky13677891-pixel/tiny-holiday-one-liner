"""Write the Name a Tiny Holiday entry to /output/entry.txt."""
import os

# The line is built from short pieces so the file stays easy to read.
PARTS = [
    "National Almost Day:",
    "celebrate one thing you nearly finished—",
    "send the draft, water the plant,",
    "forgive the unread book.",
]

ENTRY_TEXT = " ".join(PARTS).replace("— ", "—")


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 140, "entry must be 1 to 140 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
