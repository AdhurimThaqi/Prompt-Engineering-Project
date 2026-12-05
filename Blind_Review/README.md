# Blind review

**What it is.** Other students compare the simple prompt (A1) with the final version
(B4.1). They see two results, X and Y, and do not know which is which. I am not a neutral
judge of my own tool, so their answers count more than mine.

**State:** the form is ready and online. There are no student answers yet.

**AI reviewers (not students), 05.12.2026.** `ai_review.py` gave two AI models the same form (same notes,
same X/Y order, no labels). Answers in `ai_answers/`, count them with `python Blind_Review/score_review.py ai_answers`.
They disagreed: Claude Haiku 4.5 chose the final version 7 of 7, Gemini 3.7 Flash chose the simple prompt 5 of 7.
Together 9 to 5 for the final version. This is not a replacement for the student review.

**Link for reviewers:** <https://adhurimthaqi.github.io/Prompt-Engineering-Project/review/>

## Step by step

1. Send reviewers the link above, or the file `review.html`. Both are the same.
2. Ask them not to look at the rest of the project first.
3. They fill in the form (15 to 20 minutes) and press *Save my answers as a file*.
4. They send back `answers_<code>.json`. The form itself uploads nothing.
5. Put every file into `answers/`.
6. Run `python Blind_Review/score_review.py`. It counts everything, also disagreement.

## Files

| File | What it is |
|---|---|
| `review.html` | the form, also online as `docs/review/` |
| `key.json` | which side is which. Do not show it to reviewers before they are done |
| `make_review.py` | builds the form. The order comes from a fixed seed, so it is always the same |
| `score_review.py` | counts the answers |

## Limits

- The project is public, also `key.json`. Somebody who searches can find out which side is
  which. The form asks reviewers not to look, and it has no link to the project.
- The two results look different, so a reviewer may recognise a style.
- The form has no names in it. Reviewers choose a code such as R1.
