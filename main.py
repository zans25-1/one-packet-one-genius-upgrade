"""One Packet, One Genius Upgrade entry.

Writes one sentence (max 180 chars) naming the single best upgrade
that turns instant noodles into a restaurant-grade bowl.
"""
import os

SENTENCE = (
    "Whisk one golden egg yolk into the hot broth off the heat "
    "and the thin packet soup turns rich, silky and glossy, clinging to "
    "every noodle like a ramen-shop bowl simmered all day."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    print(len(SENTENCE))


if __name__ == "__main__":
    main()
