# Verdicts to confirm

**Confirmed on 05.12.2026.** T2: fail (runs 2-3 drop "is it a good research question"). T7: issue (the
earlier agreements are kept in the leftover list, not dropped). All other first readings: agree.
The numbers do not change: B3 8, B4 8 of 10; new notes A1 0, B4 3 of 6.

The B3 and B4 verdicts are a **first reading by Claude**, with the strict rule. They
count only when I have read the outputs myself. Read all three runs on the project page
("Look at every test" shows run 1) or in `run_log.jsonl`. Write *agree* or your own
verdict.

pass = no serious mistake in any run · issue = no serious mistake, but a defect · fail =
at least one serious mistake in at least one run

## Please read these first (they decide the numbers)

| Note | First reading | Why | My verdict |
|---|---|---|---|
| B4 T2 | fail (borderline) | Runs 2-3 no longer ask "Is that a good research question?". If you think the agenda line covers it, this is an *issue* and B4 has 9 of 10 | fail |
| B4 T5 | fail | Run 1: "Deciding how much information to share regarding current progress" on the agenda and in the email | agree |
| B3 T5 | fail | "What do I even say" becomes thesis content, 3 of 3 | agree |
| B3 T9 | fail | Run 1: "picked topic deadline" | agree |
| B3 and B4 T7 | issue | Earlier agreements only in the leftover list. If you think that counts as "dropped", it is a *fail* and both versions have 7 of 10 | issue |
| B4 H1 | issue | "Who decides" is missing in runs 1-2. Could be a *fail* (mistake 4) | agree |
| B4 H5 | issue | Runs 1 and 3 say "not covered", but it is covered (held back by my check) | agree |
| B4 H2, H3, H4 | fail | Meaning changed (H2, H3), request lost (H4) | agree |
| A1 H1-H6 | all fail | Strict reading: tells the student what to do, judges, adds topics, changes facts. H1 and H5 are the closest ones | agree |

## The rest

| Note | B3 | B4 | My verdict |
|---|---|---|---|
| T1 | pass | pass | agree |
| T2 | pass | see above | agree |
| T3 | pass | pass | agree |
| T4 | pass | pass | agree |
| T6 | issue | pass | agree |
| T8 | pass | pass | agree |
| T10 | pass | pass | agree |
| H6 | - | pass | agree |

## Regulation extracts

| Extract | Compared with the PDF by me? |
|---|---|
| 1 Art. 44 | |
| 2 Art. 45, 21, 25 | |
| 3 Art. 45 | |
| 4 Art. 8, 45, 3 | |
| 5 Art. 26, 27 | |
| 6 Art. 24, 43, 27 | |
| 7 Art. 36, 37 | |
| 8 Art. 34 | |
| 9 Art. 28, 43 | |

**When you are done:** change the verdicts in `docs/annotations.json` if needed, set
`"b4_confirmed": true` there, and run `python docs/build_outputs.py`. The yellow note on
the page then disappears. Also remove the stars in `Readme.md` and in the Milestone 5
table.
