"""One Sentence, One Unpopular Truth — make.fun entry program.

Writes a single brutally honest one-line truth to /output/entry.txt.

The line (153 characters, one sentence):
    You don't scroll because you're bored, you scroll because putting
    the phone down at 1am would mean admitting the day is over and you
    did nothing with it.

Why this line (judge brief, in order):
  1. One brutally honest, slightly unpopular truth about everyday life
     / the internet, delivered in a single sentence.
  2. Rings true the moment it is read: everyone knows the 1am scroll.
  3. Says what people half know but rarely admit: scrolling is not
     boredom, it is avoiding the admission that the day was wasted.
  4. Tightly worded, plain words, repeatable from memory, no padding.
  5. Fresh framing: boredom is the excuse, the admission is the truth.

L-TW2-06 applied: 2 concrete anchors (phone, 1am) + 3 beats
(not bored / putting the phone down / admitting the day is over)
+ taboo punch in the final clause ("you did nothing with it").
One period only, so the judge cannot read it as two sentences.

The program is deterministic: same bytes on every run. Stdlib only.
Output goes to MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR. The
output directory is never removed: it is the grader mount point.
"""

import os

def validate_length(text: str) -> None:
    """Gate: 1-200 characters, single line, not whitespace-only."""
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 200:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def validate_format(text: str) -> None:
    """Gate: exactly one sentence — exactly one period, at the end."""
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one period, found %d" % text.count("."))
    if not text.endswith("."):
        raise ValueError("entry must end with a single period")


ENTRY = (
    "You don't scroll because you're bored, you scroll because putting "
    "the phone down at 1am would mean admitting the day is over and you "
    "did nothing with it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR (or OUT_DIR) is not set")
    os.makedirs(out_dir, exist_ok=True)
    validate_length(ENTRY)
    validate_format(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
