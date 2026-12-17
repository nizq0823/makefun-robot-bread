"""One Image: A Friendly Robot Trying to Bake Bread: copy the bundled image to /output/entry.png."""
# One friendly robot, one loaf, and a lot of flour.
import shutil
from pathlib import Path

MAX_BYTES = 1048576
IMAGE_NAME = "robot.png"


def ship():
    src = Path(__file__).resolve().parent.joinpath(IMAGE_NAME)
    if not 0 < src.stat().st_size <= MAX_BYTES:
        raise ValueError("image size out of range")
    dest = Path("/output/entry.png")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    except OSError:
        pass
    print(dest)


if __name__ == "__main__":
    ship()
