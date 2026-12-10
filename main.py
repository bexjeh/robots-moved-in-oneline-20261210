"""Robots Moved In one-line joke entry.

Writes a single-line joke about a robot vacuum quietly taking over
an everyday chore -- mapping the flat, then complaining to the landlord
about the furniture -- to entry.txt in the output directory.
"""

import os

JOKE = "My robot vacuum mapped the flat, then emailed the landlord a complaint about my furniture layout."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
