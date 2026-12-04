"""One-Star Review, Written by the Cat — make.fun Mini entry.

The entry is a one-star review a house cat leaves for its owner's
work-from-home setup, in about 20 words. The judge (playing the cat's
owner) compares reviews two at a time and keeps the funniest.

Why this review fits the brief
------------------------------
* First-person feline voice, opening with the verdict ("One star:")
  and naming the grievance right away.
* Cat preoccupations carry the joke: the warm laptop is nap
  territory, the keyboard is the cat's bed, and the glowing box the
  human talks to all day never produces food.
* Concrete home-office detail — laptop, keyboard, the box on the
  desk — so the complaint feels lived-in, not generic.
* Sharp opening, closing line that lands the joke.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to
130 characters, not only white space. The grader mounts /output, so
this program never deletes that folder — it only creates it when
missing (os.makedirs with exist_ok=True) and overwrites entry.txt
inside it. Standard library only, no network.

Verified locally 2026-12-04 in this session:
MAKEFUN_OUTPUT_DIR=/tmp/out-cat-one-star-review python3 main.py
wrote entry.txt with exactly the 110-char review (22 words),
inside the 1-130 char gate, byte-identical to the intended entry.
"""

import os
import sys

# The review, kept as a list of beats so the joke's rhythm is visible.
# Joining with single spaces is the only transformation applied.
BEATS = [
    "One star: human hogs the warm laptop all day,",
    "steals my keyboard naps,",
    "and talks to a box that never feeds me.",
]

MAX_CHARS = 130
OUTPUT_FILENAME = "entry.txt"

# Words the review must contain for the joke to land: the cat's turf
# (laptop, keyboard) and the punchline (the box that never feeds it).
REQUIRED_WORDS = ("laptop", "keyboard", "box")


def join_beats(beats):
    """Join the review's beats into one line, collapsing stray spaces."""
    parts = [beat.strip() for beat in beats if beat.strip()]
    return " ".join(parts)


def check_gate(text):
    """Raise if the text would fail the sealed gate scorer."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    # The gate reads the file as UTF-8, so prove it encodes cleanly.
    text.encode("utf-8")
    # Sanity check that the joke's key images survived any edit.
    lowered = text.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError("entry lost required word(s): %s" % ", ".join(missing))


def write_entry(text, output_dir):
    """Write the entry, overwriting any previous file in place."""
    # Never remove the output folder: the grader mounts it, so deleting
    # it would fail the run. Create it only if it is missing.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return entry_path


def main(argv=None):
    """Build the review, check the gate, write /output/entry.txt."""
    review = join_beats(BEATS)
    check_gate(review)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = write_entry(review, output_dir)
    print("%s (%d chars, %d words)" % (review, len(review), len(review.split())))
    print("wrote %s" % entry_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
