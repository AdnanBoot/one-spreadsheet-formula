#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour.

One reusable Google Sheets formula that totals a raw list by category --
no pivot table, no drag-down, no manual subtotal pass. main.py writes the
formula guide (formula + tiny example table + when-to-use line + error
checklist) to /output/entry.txt, inside the 1-1000 character gate.

Stdlib only -- the grader has no third-party packages.
"""

import os

# --- the formula: one QUERY that builds the whole summary table ---
FORMULA = (
    '=QUERY(A2:B,"select A, sum(B) where A is not null group by A '
    'order by sum(B) desc label A \'Category\', sum(B) \'Total\'",0)'
)

EXAMPLE = (
    "Pens  12\n"
    "Paper  8\n"
    "Pens  5\n"
    "Paper  3"
)

RESULT = (
    "Category  Total\n"
    "Pens      17\n"
    "Paper     11"
)

WHEN = (
    "any list you would otherwise sort and subtotal by hand, or build a "
    "pivot table for -- sales by product, hours by project, spend by "
    "category. One paste replaces the whole manual pass, however long "
    "the list grows."
)

CHECKS = (
    "- Wrong range: A2:B must start at the first data row; a header "
    "inside the range becomes a category of its own.\n"
    "- Text in B: \"12\" or \"$12\" sums as 0 -- strip symbols and "
    "spaces first.\n"
    "- Blanks in A: dropped by the filter; a stray space in A makes "
    "a phantom group.\n"
    "- Locale: where ; is the argument separator, use ; between the "
    "three QUERY arguments."
)

SECTIONS = [
    "ONE FORMULA: TOTAL BY CATEGORY -- NO PIVOT TABLE",
    "Google Sheets. Paste into any empty cell:",
    "",
    FORMULA,
    "",
    "EXAMPLE -- raw list in A:B",
    EXAMPLE,
    "",
    "Result, built by the one formula:",
    RESULT,
    "",
    "WHEN TO USE: " + WHEN,
    "",
    "ERROR CHECKLIST",
    CHECKS,
]


def build_guide():
    """Assemble the guide; keep it inside the 1-1000 char gate."""
    text = "\n".join(SECTIONS)
    if not 1 <= len(text) <= 1000:
        raise SystemExit("guide is %d chars, must be 1-1000" % len(text))
    return text


def main():
    text = build_guide()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
