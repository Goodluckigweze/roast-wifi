#!/usr/bin/env python3
"""Roast Your Wi-Fi — one brutal line.

The entry program writes a single roast line to /output/entry.txt.
The roast: a Wi-Fi network that surrenders the moment the microwave
runs, framed as a router losing a fight to a kitchen appliance.
"Surrenders" was chosen over "dies" on the second pass: "dies" is the
default verb for a dead network and the field will be full of it, while
"surrenders" makes the router cowardly and carries the fight motif from
the second clause into the first.
"""

import os

ENTRY = "My Wi-Fi surrenders the second the microwave runs \u2014 my router lost a fight to a box that only reheats soup, and my download died at 99%."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
