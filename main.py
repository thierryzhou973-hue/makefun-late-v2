"""Late excuse one-liner entry.

The GPS reroute is the setup, the wedding is the turn,
and arriving married with someone else's bouquet is
the payoff. Three escalating beats in one sentence
keep the excuse short enough to read at a glance.
"""
import os

SETUP = "Sorry I'm late — my GPS rerouted me through my own wedding"
PAYOFF = "so I arrived late, married, and holding someone else's bouquet."
ENTRY = SETUP + ", " + PAYOFF


def write_entry():
    """Write the excuse to entry.txt in the output folder."""
    assert "bouquet" in ENTRY, "payoff missing"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
