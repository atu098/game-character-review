#!/usr/bin/env python3
"""Your game character's one-line Yelp review of you.

Writes a single English line (at most 199 characters) to entry.txt
in $MAKEFUN_OUTPUT_DIR, or /output when that variable is unset.
"""

import os

# Draft notes (candidates and why they lost or won):
# 1. Hoarding elixirs: "Hoards 99 elixirs 'for the final boss,' dies
#    to a slime holding none... I am not a character, I am his pantry."
#    Instantly recognisable, but potion-hoarding is the most obvious
#    habit in the brief, so half the field will land on some version
#    of it and the pantry punchline has to carry the whole line.
# 2. Lava pit plus AFK: specific numbers (14 deaths, 3 hours facing
#    a wall) are funny, but two habits in one line split the joke and
#    neither gets a proper closing sting.
# 3. Skipping cutscenes (chosen): one habit, a real grievance only
#    the character could have, and the complaint boomerangs -- the
#    player erased the backstory he later says is missing.
# 4. "Later was my funeral" potion variant: good last line, same
#    crowded hoarding territory as candidate 1, so it lost on novelty.
# 5. Respawn-and-sprint at the boss: clean rhythm, but "confidence is
#    not a build" could be said by anyone; the character's own voice
#    and personal stake are weaker than in the cutscene line.
# Polish: two stars read frostier and more Yelp than a raging one star,
# and the polite "Sir," lets customer-service manners sharpen the insult.

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 Skips every cutscene about my murdered "
    "family, then complains I have 'no backstory.' "
    "Sir, you speedran my trauma."
)


def main() -> None:
    # Gate self-check: 1..199 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
