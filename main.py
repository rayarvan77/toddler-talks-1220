"""A toddler negotiates bedtime like a tiny union rep."""

import os

LINE = (
    "I not sleepy, my eyes just blink slow \u2014 one more story and "
    "I pwomise to negotiate again tomorrow."
)


def speak():
    # Delivered at maximum volume, one inch from a parent's face.
    words = LINE.strip()
    assert 0 < len(words) <= 120
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(words + "\n")


if __name__ == "__main__":
    speak()
