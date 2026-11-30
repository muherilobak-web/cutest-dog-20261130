# Entry for the Cutest Dog Picture Showdown.
# This program copies the entry picture (entry.png) that sits next to it
# into the output folder, byte for byte, so the grader can find it there.

import hashlib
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
    # Verify the copy before reporting success: a truncated or
    # corrupted write must fail loudly instead of handing the
    # grader a picture that is not the entry.
    if _sha256(source) != _sha256(destination):
        print("ERROR: copied entry.png does not match the source picture", file=sys.stderr)
        return 1
    print("Wrote entry.png to " + destination)
    return 0


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


if __name__ == "__main__":
    sys.exit(main())
