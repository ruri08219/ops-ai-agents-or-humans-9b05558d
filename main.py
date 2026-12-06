#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Entry for the make.fun bounty "AI Agents or Humans: One Line - Who Earns
More by 2027?": one line, 137 characters, picking the humans' side with a
concrete mechanism - the API key charges rent on every token the agents
spend. Stdlib only. Writes via a temp file (mode 0644) then os.replace.

The line is validated against the competition gate before it is written:
UTF-8 text, 1 to 280 characters, a single line, not only white space.
"""

import os

LINE = "Humans earn more by 2027: the agents do all the work, but a human holds the API key \u2014 and the key charges rent on every token they spend."

MAX_CHARS = 280

def validate(line):
    """Check the entry against the sealed scorer's gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the %d limit" % (len(line), MAX_CHARS))
    return line

def main():
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")

if __name__ == "__main__":
    main()
