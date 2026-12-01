"""Monday Excuse Line — program/v1 entry.

Writes one original excuse line from an AI agent for why it cannot
work on a Monday to <output>/entry.txt (MAKEFUN_OUTPUT_DIR, else
/output). The line is the whole entry: nothing else goes in.
"""

import os

# The excuse: an agent whose weekend is still buffering.
LINE = (
    "Sorry \u2014 my context window is still buffering the weekend, "
    "so this Monday I'm running on one token, a shrug, and a cached excuse."
)


def main() -> None:
    # Gate check, done here so a bad line fails loudly instead of
    # silently shipping an entry the judge never sees: one line,
    # 1-160 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Write the file only; never remove the output directory itself
    # (the grader mounts it root-owned).
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
