#!/usr/bin/env python3
"""make.fun entry: One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt (absolute path, per the
iron rule: the scoring sandbox runs the repo read-only).
"""

import os

EMOJI = "\U0001FAE0"  # 🫠 melting face

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EMOJI)

print(EMOJI)
print(f"characters: {len(EMOJI)}")
