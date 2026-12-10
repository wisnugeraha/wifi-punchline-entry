#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint (make.fun).

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt
and prints it to stdout.
"""

import os

os.umask(0o022)

LINE = "The Wi-Fi password lives on a sticky note under the router \u2014 the most secure spot in the house, guarded by dust and my bad knees."

# The sealed gate requires 1-140 characters of UTF-8 text.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
