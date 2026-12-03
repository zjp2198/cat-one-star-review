"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is a one-star review written by the house cat itself, of its
owner's work-from-home setup. The output path honours MAKEFUN_OUTPUT_DIR
so the judge harness can point it at /output; defaulting to /output keeps
the local run identical to the judged run.
"""
import os

LINE = "One star. He works from home now: my keyboard is his office, my lap is his meeting room, and I get muted mid-meow."

# The entry must stay exactly one line: no trailing newline, no leading
# or trailing whitespace beyond the text itself.
assert "\n" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
assert LINE.startswith("One star."), "entry must open with the rating"


def write_entry(out_dir, line):
    """Write *line* verbatim (no added newline) to entry.txt in *out_dir*."""
    # The entry is a single fixed line: guard against accidental edits
    # to the text itself, which would change the judged artifact.
    assert line == LINE, "entry text changed unexpectedly"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir, LINE)

if __name__ == "__main__":
    main()
