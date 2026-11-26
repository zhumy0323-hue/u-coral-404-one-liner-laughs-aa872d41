#!/usr/bin/env python3
"""Write one one-line joke to /output/entry.txt.

The joke sets up a cactus as the easiest possible relationship, then
undercuts it: even the unkillable plant died, and that failure becomes
the punchline about the narrator's dating history.
"""

import os

JOKE = "I bought a cactus because I wanted a low-maintenance relationship \u2014 it still died, which honestly explains my dating history."

def main():
    assert len(JOKE) <= 200, f"joke is {len(JOKE)} characters, over the 200 limit"
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    assert JOKE.strip() == JOKE and JOKE, "joke must not be empty or padded"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
