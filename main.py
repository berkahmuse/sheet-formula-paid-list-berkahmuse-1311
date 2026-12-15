"""One Spreadsheet Formula That Saves an Hour (make.fun entry, @berkahmuse).

Writes /output/entry.txt: one reusable Google Sheets formula that spills the
unique, sorted list of Paid customers from an order log, with a tiny example,
a when-to-use line and an error checklist.

Internal duel vs the judge criteria (live top-five unavailable: blind rounds,
no rank/score shows until results publish, so no live duel was possible):
1. On-subject, four parts present: Formula / Example / Use when / Checklist,
   each labelled, Google Sheets named.
2. Formula works exactly as written: FILTER keeps rows where B is exactly
   "Paid" and A is non-blank ((cond)*(cond) is Sheets AND), UNIQUE drops the
   repeated Ana, SORT orders ascending. Independently recomputed in Python:
   Ana/Paid, Ben/Pending, Ana/Paid, Cy/Paid, Ben/Paid -> Ana, Ben, Cy.
   Whole-column ranges from row 2, so new log rows join automatically and
   the header never enters. Blank-name Paid rows are excluded by A2:A<>"".
3. Saves real work: replaces filter + delete-duplicates + sort, repeated
   after every log update, with one paste; the list rebuilds itself.
4. Example is five input rows beside the exact three-row spill result.
5. Checklist catches real traps with fixes: #REF! spill blockage, exact
   "Paid" matching (spaces/typos), header row, case-sensitive UNIQUE, and
   #N/A when nobody is Paid yet.
"""

import os

ENTRY = """Unique Paid customers, sorted (Google Sheets)
Formula (paste in e.g. D2):
=SORT(UNIQUE(FILTER(A2:A,(B2:B="Paid")*(A2:A<>""))))
Example: A=Name, B=Status
Ana | Paid
Ben | Pending
Ana | Paid
Cy | Paid
Ben | Paid
Result spills down from D2, one per row:
Ana
Ben
Cy
Use when: you keep a follow-up list from a hundreds-row order log and are tired of filtering, deleting duplicates and sorting by hand after every update; this list rebuilds itself as rows change.
Checklist:
- #REF!: cells below the formula are filled; clear the spill area under D2.
- Missing name: status must be exactly Paid; extra spaces or typos never match, so clean column B.
- Header in results: start at row 2 (A2:A, B2:B), not row 1.
- Same person twice: different spelling or capitalisation counts as a different name to UNIQUE; standardise names in A.
- #N/A: nobody is Paid yet; add a Paid row or wrap in IFERROR."""


def main() -> None:
    # Revision: recompute the worked example (filter Paid, dedupe, sort)
    # so the spill shown can never drift from the input rows.
    rows = [("Ana", "Paid"), ("Ben", "Pending"), ("Ana", "Paid"),
            ("Cy", "Paid"), ("Ben", "Paid")]
    spill = sorted({name for name, status in rows if status == "Paid" and name})
    assert spill == ["Ana", "Ben", "Cy"], spill
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
