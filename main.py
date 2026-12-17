import os

ENTRY = "Whisk 4g ceremonial matcha + 10g sugar/honey with 40g water at 75C until glossy, no lumps. Fill glass with 120g ice, pour 150g cold milk, then float matcha slowly over the back of a spoon. Tip: 75C water, never boiling — boiling makes matcha bitter and dull; whisk paste first, then layer."


def emit():
    """Write the entry where the grader reads it, and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    emit()
