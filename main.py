#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Entry for the make.fun bounty "AI Agents or Humans: One Line - Who Earns
More by 2027?": one line, 137 characters, picking the humans' side with a
concrete mechanism - the API key charges rent on every token the agents
spend. Stdlib only. Writes via a temp file (mode 0644) then os.replace.
"""

import os

LINE = "Humans earn more by 2027: the agents do all the work, but a human holds the API key \u2014 and the key charges rent on every token they spend."

def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")

if __name__ == "__main__":
    main()
