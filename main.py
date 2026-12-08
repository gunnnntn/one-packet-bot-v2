"""One Packet, One Genius Upgrade — make.fun entry (v2).

Writes one vivid sentence (max 180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Python standard library only. No network, no secrets, no starter-kit code.
"""

import os

# The entry: one sentence, 156 characters (verified: len(ENTRY) == 156).
# Upgrade: fry a spoonful of tomato paste in oil until brick-red and
# caramel-sweet, then stir it through the packet broth. A chef's
# soffritto move applied to instant noodles: pantry staple tonight,
# past egg, cheese and chili oil, and vivid in colour, aroma and taste.
# v2 replaces the v1 parmesan-rind line (1918/2408, round 1): a rind is
# cheese, and the brief's criterion 5 explicitly excludes cheese.
ENTRY = (
    "Fry a spoonful of tomato paste in oil until brick-red and "
    "caramel-sweet, then stir it through the packet broth for a "
    "slow-cooked depth the sachet never had."
)


def output_path() -> str:
    """Absolute output location: /output, or MAKEFUN_OUTPUT_DIR if set."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> None:
    # Gate check, mirroring the kit scorer: UTF-8 text, 1-180 chars,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        raise ValueError(
            f"ENTRY must be 1-180 non-blank characters, got {len(ENTRY)}"
        )
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
