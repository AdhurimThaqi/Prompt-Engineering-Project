# Blind review

**What it is.** Other students compare the simple prompt (A1) with the final version
(B4.1). They see two results, X and Y, and do not know which is which. I am not a neutral
judge of my own tool, so their answers count more than mine.

**State:** the form is ready and online. There are no answers yet.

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
