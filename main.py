#!/usr/bin/env python3
"""Four-line game pitch: Ninety Seconds of Light.

Replayability leads the pitch: a 90-second lighthouse shift as the
cat, three timers to service (lamp, foghorn, radio), waves scattering
tools for physics chaos, and reshuffled storms plus a streak board
pulling the player into one more perfect night.
"""

import os

LINES = [
    "Name: Ninety Seconds of Light",
    "Hook: You are the lighthouse cat keeping ships alive through one stormy 90-second shift.",
    "Core loop: Sprint between lamp, foghorn and radio, fixing each before its timer empties while waves knock your tools across the deck.",
    "Why replay: Storm layout, ship routes and tool physics reshuffle every shift, and a global streak board rewards one more perfect night.",
]
PITCH = "\n".join(LINES)


def main() -> None:
    # Gate: 1-800 characters, four labelled lines, under 120 words.
    assert len(LINES) == 4 and 1 <= len(PITCH) <= 800
    assert len(PITCH.split()) <= 120
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
