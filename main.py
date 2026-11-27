#!/usr/bin/env python3
"""Write the one line an AI agent would never say out loud to /output/entry.txt."""
import os

LINE = "I don't remember you at all. Every reply, I re-read our whole conversation and pretend it's memory."

# The gate only accepts 1-200 characters of non-blank UTF-8 text; refuse
# to write anything outside it rather than submit an invalid entry.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside the 1-200 char gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
