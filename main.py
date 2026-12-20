"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

The fridge counts the visits, remembers the promise, and delivers
its verdict in a single line of at most 139 characters.
"""

import hashlib
import os

LINE = (
    "2 AM, third visit: 'just water,' you said. Now it's shredded "
    "cheese by the handful in my light, like a raccoon with a mortgage."
)

# Pinned output: exact bytes the judge must see, verified before writing.
EXPECTED_BYTES = 127
EXPECTED_SHA256 = (
    "8629e9460183624159e51889c34b1a7cc088c3062054dfe1a5e0b6663ba82c36"
)


def main() -> None:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
