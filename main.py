import os

ENTRY = """Subjects: [Name], quick idea for [team] / Saw [trigger] at [company] / [Result] without [pain]?
Hi [Name] — noticed [specific trigger]. Teams like yours use [product] to get [result] without [pain]. Worth a 15-min look at how [similar company] did it?
CTA: Open to Thursday 10:00 or 14:00?
Follow-up: [Name], closing the loop — if [pain] isn't a priority, I'll disappear. If it is, one reply gets you the 2-min teardown."""


def emit():
    """Write the entry where the grader reads it, and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    emit()
