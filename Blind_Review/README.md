# Blind review

1. `python Blind_Review/make_review.py` builds `review.html` (already done).
2. Send reviewers **only** `review.html`, not the link to this repository: `key.json` says which side is which.
3. Put every returned `answers_*.json` into `answers/`.
4. `python Blind_Review/score_review.py` counts everything, also disagreement.

The file has no names in it. Reviewers choose a code such as R1.
