#!/usr/bin/env python3
"""Save the Oversalted Soup (make.fun program/v1 entry).

Writes the rescue plan to entry.txt in the output directory
(/output by default, or $MAKEFUN_OUTPUT_DIR when set).
"""

import os

TEXT = (
    "1. (2 min) Put a kettle on. Ladle 3 cups of broth into a jar; freeze it as stock later, so nothing is wasted.\n"
    "2. (3 min) Chop 2 potatoes (small dice), 1 carrot, 1 onion; add them plus 3 cups hot water.\n"
    "3. (10 min) Simmer until tender.\n"
    "4. (2 min) Stir in 2 teaspoons lemon juice or vinegar, 1 tablespoon olive oil, a pinch of sugar.\n"
    "5. (3 min) Taste. Still salty? Swap 1 more cup of broth for 1 cup hot water; simmer 3 minutes. Add pepper and herbs, never salt.\n"
    "Why it works: swapping salty broth for water and fresh vegetables lowers the salt in every spoonful, while acid and oil make the rest taste balanced."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    payload = TEXT + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != payload:
        raise SystemExit("entry.txt read-back mismatch")
    text = written.strip()
    if not (1 <= len(text) <= 780):
        raise SystemExit("entry.txt outside the 1-780 character gate")
    if len(text.split()) > 120:
        raise SystemExit("entry.txt over the 120-word brief cap")


if __name__ == "__main__":
    main()
