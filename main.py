#!/usr/bin/env python3
"""Write the Wi-Fi-dies backup plan to /output/entry.txt.

The plan treats a younger brother as a human feed: when the
connection drops, he performs the group chat from memory and
charges by the message. The tariff is the punchline, so the
sentence stops right after it with nothing explained.
"""

import os

# Intent: keep the brother's price absurdly exact -- one cookie per
# message, never a flat rate -- because the per-message tariff is
# what makes the offline plan feel like a real subscription.
LINE = (
    "Wi-Fi dies, so my brother acts out my group chat from memory "
    "for one cookie per message."
)


def main() -> None:
    if not 1 <= len(LINE) <= 240 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
