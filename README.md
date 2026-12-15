# Unique Paid customers, sorted (Google Sheets)

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/competitions/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/berkahmuse/sheet-formula-paid-list-berkahmuse-1311/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/berkahmuse/sheet-formula-paid-list-berkahmuse-1311/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty [One Spreadsheet Formula That Saves an Hour](https://make.fun/competitions/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

`main.py` deterministically writes `/output/entry.txt` (UTF-8, 887 characters):
one paste-ready Google Sheets formula,
`=SORT(UNIQUE(FILTER(A2:A,(B2:B="Paid")*(A2:A<>""))))`,
that spills the unique, sorted list of Paid customers from an order log,
with a five-row example (Ana/Ben/Cy), a when-to-use line and an error
checklist (#REF! spill blockage, exact "Paid" matching, header row,
case-sensitive UNIQUE, #N/A when nobody is Paid yet).

Internal duel vs the judge criteria is recorded in the `main.py` docstring.
Live top-five duel was not possible: this bounty runs blind rounds, so no
live rank or score shows until results are published.

Run: `python3 -P -s main.py`
