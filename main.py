"""Review left by the 3 a.m. mosquito.

Time, room detail and bite site all have to fit inside a
hundred characters, so the joke is a tasting menu of one.
"""

import os

REVIEW = (
    "3 a.m., behind your pillow, left ankle: I booked the "
    "tasting menu and you were the only course."
)


def buzz():
    if len(REVIEW) > 100:
        raise SystemExit("review runs long")
    for required in ("3 a.m.", "pillow", "ankle"):
        assert required in REVIEW
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read().strip() == REVIEW
    assert "\n" not in REVIEW, "one line only"
    print("five stars:", len(REVIEW), "chars, would bite again")


if __name__ == "__main__":
    buzz()
