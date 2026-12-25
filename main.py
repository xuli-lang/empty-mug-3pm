"""Empty Mug, 3 PM — make.fun bounty entry.

Writes one text message (1-160 characters) to /output/entry.txt,
as if an empty coffee mug on a desk were texting its owner at 3 PM
begging for a refill.
"""

import os
import sys

TEXT = "It's 3 PM. I'm empty, you're yawning, and we both know how this ends. One more refill and nobody has to witness you napping at your desk. — Your mug"

MAX_CHARS = 160


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        print(
            f"ERROR: entry text is {len(TEXT)} characters, "
            f"but the bounty requires 1-{MAX_CHARS}. Refusing to write.",
            file=sys.stderr,
        )
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
