"""Placard from 3026: a deadpan museum label for a 2026 remote control."""

import os

ENTRY = "EXHIBIT 7 — REMOTE CONTROL: in 2026 humans pointed this wand at a glowing wall and fought over who lost it, while the couch quietly ate one a year and nobody ever found the one that worked."
LIMIT = 280

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
