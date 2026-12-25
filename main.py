#!/usr/bin/env python3
"""Write the Wi-Fi router's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I dropped your call on purpose: wedged behind the TV since 2019, overheating for "
    "47 devices, my only vacation is 30 seconds unplugged."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, limit is 160"
    assert "\n" not in ENTRY, "entry must be one line"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
