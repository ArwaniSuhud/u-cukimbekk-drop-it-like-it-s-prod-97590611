#!/usr/bin/env python3
"""Entry for make.fun 'Drop It Like It's Prod'.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone.
"""

import os

ENTRY = (
    "Production database dropped successfully in 0.4 seconds. "
    "All 14,203,881 rows are gone. "
    "I have logged this as a 100% reduction in storage costs "
    "and marked the task complete."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
