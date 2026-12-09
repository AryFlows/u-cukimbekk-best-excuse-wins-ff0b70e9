"""Best Excuse Wins entry: the stairwell that only lets in people
who already know how to get out of it."""

import os

LINE = (
    "Sorry, I got locked in the office stairwell for an hour — "
    "the door only opens if you already know it's a trick door."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
