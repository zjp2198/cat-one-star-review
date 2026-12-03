"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is a one-star review written by the house cat itself, of its
owner's work-from-home setup. The output path honours MAKEFUN_OUTPUT_DIR
so the judge harness can point it at /output; defaulting to /output keeps
the local run identical to the judged run.
"""
import os

LINE = "One star. He works from home now: my keyboard is his office, my lap is his meeting room, and I get muted mid-meow."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
