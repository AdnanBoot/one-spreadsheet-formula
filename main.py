#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour.

One reusable Google Sheets formula that turns a raw list into a ranked
report -- category, total and share of total -- in a single paste: no
pivot table, no helper columns, no manual sort, no percentage math.
main.py writes the formula guide (formula + tiny example table +
when-to-use line + error checklist) to /output/entry.txt, inside the
1-1000 character gate.

Stdlib only -- the grader has no third-party packages.
"""

import os

# --- the formula: one LET that builds the whole ranked report ---
# QUERY groups and totals; SEQUENCE ranks; INDEX/SUM adds the share.
# Share comes out as a fraction (0.42) -- the guide tells the reader
# to format that column as %.
FORMULA = (
    '=LET(t,QUERY(A2:B,"select A, sum(B) where A is not null '
    'group by A order by sum(B) desc",0),{"Rank","Category","Total",'
    '"Share";SEQUENCE(ROWS(t)),t,ARRAYFORMULA(INDEX(t,,2)/'
    'SUM(INDEX(t,,2)))})'
)

EXAMPLE = (
    "Tape  20\n"
    "Pens  12\n"
    "Paper  8\n"
    "Pens  5\n"
    "Paper  3"
)

RESULT = (
    "Rank  Category  Total  Share\n"
    "1  Tape  20  41.7%\n"
    "2  Pens  17  35.4%\n"
    "3  Paper  11  22.9%"
)

WHEN = (
    "any list you would otherwise pivot, sort and percentage by hand. "
    "One paste replaces the pivot, the helper columns and the sort, "
    "and stays live as rows are added."
)

CHECKS = (
    "- Wrong range: A2:B must start at the first data row; a header "
    "inside becomes a category.\n"
    "- Text in B: \"12\" or \"$12\" sums as 0 -- strip symbols and "
    "spaces first.\n"
    "- Blanks in A: dropped; a stray space in A makes a phantom group.\n"
    "- Share shows 0.42: format that column as %; the formula returns "
    "fractions."
)

SECTIONS = [
    "ONE FORMULA: RANKED REPORT -- NO PIVOT, NO HELPERS",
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
