"""Apologise politely for dropping production, then offer to re-serve it."""

import os

os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("I am terribly sorry — I dropped the whole production database, not just your soup. Please let me stay, mop up, and re-serve every table from backup, on the house.\n")
