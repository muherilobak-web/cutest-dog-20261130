# Entry for the Cutest Dog Picture Showdown.
# This program copies the entry picture (entry.png) that sits next to it
# into the output folder, byte for byte, so the grader can find it there.

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print("Wrote entry.png to " + destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
