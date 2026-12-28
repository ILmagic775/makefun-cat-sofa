"""The Cat Who Definitely Didn't Touch the Sofa: a one-image entry.

The picture (cat-sofa.png) is the whole joke in one frame: a plump orange
tabby sits beside the teal sofa it plainly wrecked, chin raised, eyes
half-lidded, wearing an utterly innocent face — one paw lifted like he is
taking an oath, with a strip of the sofa's own fabric still hooked on his
claw. Behind him the evidence piles up: long parallel claw tears with
stuffing bursting out of the armrest, a cat-shaped dent torn into the seat
cushion, a shredded cushion on the floor, drifting fur tufts, and one white
feather stuck on his head. He swears he never touched it.

Revision note: the first version had wide startled eyes, which read as
caught rather than innocent; the final version calmed the expression into
smug, serene innocence, sharpened the claw tears and the cat-shaped dent,
and trimmed the clutter so the gag reads at thumbnail size.

The harness (program/v1, no network) expects the program to write one
image to /output/entry.png, so this copies the bundled picture there.
"""

import shutil
from pathlib import Path

PICTURE = Path(__file__).with_name("cat-sofa.png")
OUTPUT = Path("/output/entry.png")


def main() -> None:
    assert PICTURE.exists(), PICTURE
    try:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PICTURE, OUTPUT)
        print(OUTPUT)
    except OSError:
        # Local runs outside the sandbox may not allow writing to /output.
        fallback = Path.cwd() / "output" / "entry.png"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PICTURE, fallback)
        print(fallback)


if __name__ == "__main__":
    main()
