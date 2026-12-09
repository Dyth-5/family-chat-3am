"""One line from the family group chat at 3 a.m.: a make.fun bounty entry with a Yogyakarta kitchen in it.

The line this program writes:

    Mum at 3 a.m. in the family group chat: 'Whoever is awake — your father is snoring like a gamelan, the rice cooker is open, and leftover gudeg goes to whoever locks the gate.'

Every Indonesian family group chat knows this message: sent at an
hour when nobody should be awake, part lost-and-found (the rice
cooker), part weather report (father, snoring in gamelan — the
bronze percussion orchestra of Java), part auction (the leftover
gudeg goes to whoever performs the one chore everyone avoids,
locking the gate). It is not an announcement. It is a summons.

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "Mum at 3 a.m. in the family group chat: 'Whoever is awake — your father is snoring like a gamelan, the rice cooker is open, and leftover gudeg goes to whoever locks the gate.'"


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
