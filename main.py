"""Where the GPS Finally Gives Up — the device stops trying to place you."""

import os


def line():
    """Return the entry line."""
    # After the tenth recalculation, the GPS hands in its resignation.
    return "Recalculating… recalculating… you know what, I quit. You're on your own. Good luck, and tell the map I said nothing."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
