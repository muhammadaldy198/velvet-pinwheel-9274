# SPDX-License-Identifier: MIT
"""Write the escaping-laundry frame to /output/entry.png.

The picture ships beside this entrypoint as one square JPEG. The
gate accepts a whole PNG or JPEG up to 1 MiB and 1024 by 1024
pixels, so the run copies the shipped bytes unchanged. Nothing is
rendered, fetched, or decoded in the grader sandbox.
"""

import os
import shutil


def shipped_frame():
    """Find the frame stored next to this program."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "scene.jpg")


def main():
    """Copy the frame to the output path the gate reads.

    Creating the folder first keeps a bare sandbox completing.
    """
    target = "/output/entry.png"
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(shipped_frame(), target)


if __name__ == "__main__":
    main()
