"""LateAgain: write one App Store description to /output/entry.txt.

Deterministic, standard library only, no network, clock, or model calls.
Output is a fixed 452-character text, inside the 1-500 character gate.
The listing pitches an excuse-generator app and embeds one
93-character late-to-work excuse as its sample line.
"""

import os

TEXT = """LateAgain: boss-ready excuses for being late, in one tap.

Running 10 minutes—or two hours—behind? Tell LateAgain how late you are, slide from believable to absurd, and copy a line like: "My alarm went off; my cat sat on it, reclassified it as furniture, and demanded negotiations."

• Tones for strict, chill, or sarcastic bosses
• History so you never repeat an excuse
• One-tap copy for chat or email

Download LateAgain: arrive late, land the line."""


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the bytes identical on every platform/run.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
