#!/usr/bin/env python3
"""One Word for Your Wi-Fi.

The entry word is "Situationship": the Wi-Fi is there when it feels like
it, gone when you need it most, and it will never commit to a stable
connection. Funny at once, painfully true of home Wi-Fi, fresh next to the
usual "slow" or "unreliable", and it works as a network name with no
context needed.

The program writes exactly that one word to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader's sandbox), UTF-8, no trailing newline,
mode 0644 so the collector can read it.
"""

import os
import stat

WORD = "Situationship"

# Gate for this bounty: /output/entry.txt must be UTF-8 text of 1 to 20
# characters, not only white space. Refuse to write anything else.
assert 1 <= len(WORD) <= 20 and WORD.strip(), "entry word fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = WORD.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)
    print(WORD)


if __name__ == "__main__":
    main()
