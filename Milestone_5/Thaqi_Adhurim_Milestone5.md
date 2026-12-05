# PROMPT H26 - Milestone 5: Near-final Product & Evidence Check

**Student:** Adhurim Thaqi
**Project:** Modality 1 (Text) - Bachelor Thesis Meeting Prep Coach
**Date:** 30.11.2026
**Format:** Individual project
**Project page:** <https://adhurimthaqi.github.io/Prompt-Engineering-Project/>

---

## 1 · What this milestone delivers

The brief asks for a product close to its final form, and for a check that the
evidence is complete: tests, failures, limits and responsible-use decisions must
be traceable.

| Deliverable | Where | State |
|---|---|---|
| Final workflow B4.1 | `Prototype/workflow_b4.py`, notebook section 8 | Runs end to end |
| Tool for students | `Prototype/coach.py` | Ready |
| Three scenarios, each with agenda, questions, email | Project page, "The product" | Ready, unedited run 1 |
| User guide and boundaries | `Product/User_Guide_and_Boundaries.md` | Ready |
| Project page, Milestone 4 design with old and new content | `docs/` | Ready |
| 44 offline tests for the code checks | `Prototype/test_workflow.py` | 44 of 44 pass |
| All runs since the start, with input and output | `run_log.jsonl` | Complete |
| Every prompt, word for word | `Prompt_Folder/Prompt_Log.md` | Complete |
| Whole project in one document | `Documentation/Project_Documentation.pdf` | Ready |
| Blind review form and counting script | `Blind_Review/` | Ready to send, **not done yet** |
| My confirmation of the B3/B4 verdicts | `Verdicts_to_confirm.md` | **Not done yet** (update: done 05.12.2026) |

---

## 2 · What happened to the M4 revision plan

| M4 item | Done? | Success test from M4 | Result |
|---|---|---|---|
| 1 Email guard in code | yes | 0 runs flagged on T1-T10 | **Met:** 0 of 30. The guard never had to step in: the item-only input and the new prompt were already enough |
| 2 Opening and next steps by code | yes | No "Opening" line in any email | **Met** |
| 3 Framing statements | partly | S3 timeline and T7 earlier agreements are concerns in 3/3 | **S3 met. T7 not met:** they are in the leftover list, not on the agenda |
| 4 Quote-anchored questions | yes | No meaning change in S1-S3 and T5 | **Not met.** Better, not solved (T5, H2, H3) |
| 5 Regulations inside the workflow | yes | Cited where documented, refused where not | **Met** on T1, T9, S2, S3. One question (repeating the thesis) is answered differently between runs |
| 6 Second model | yes | Same flags table | **Done:** 1 of 30 flagged, a false alarm |
| 7 Blind review | prepared | Scores before M5 | **Not met.** Form is ready, reviewers still to be asked |

---

## 3 · The evidence

### Results

| | A1 | B1 | B2 | B3 | B4 |
|---|---|---|---|---|---|
| Ten known notes without a hard fail (goal 8) | 4 | 2 | 7 | 8 * | 8 * |
| Six new notes without a hard fail | 0 * | - | - | - | 3 * |
| Runs flagged by `checks.py` (of 30) | - | 19 | 3 | 0 | 0 |
| Runs where a deadline appears that is not in the note (of 30) | - | 21 | 19 | 2 | 0 |

\* First reading made with AI (Claude), strict rule, **to be confirmed by me**.
*Update 05.12.2026: confirmed by me. T2 stays a fail, T7 stays an issue; the numbers do not change.*

B4.1 (same prompts, code-only changes) was run again on all 16 notes: 0 of 30 flagged,
0 deadline drift. H5 is now answered right in 3 of 3 runs, and the lost request in H4 is
shown to the student in 3 of 3. T5 still lets something personal through in 1 of 3 runs.

### What I take from it

1. **The baseline fails by answering, the final version fails by rewording.**
   A1 says "No." to a research question. B4 never gave a judgement and never
   invented a rule in 48 test runs. Its mistakes are smaller: a changed meaning, a
   lost half sentence.
2. **8 of 10 was too optimistic.** The known notes had shaped the versions. On six
   new notes, written after the freeze, only 3 of 6 pass. The baseline gets 0 of 6,
   so the gain is real, but the first number must not stand alone.
3. **The automatic check is not enough.** B3 had 0 of 30 flags and still had two
   failed cases. Reading found them. A new check (deadline anywhere) was added
   afterwards, and it also shows that B2 was worse than M4 said (19 of 30).
4. **Code transfers, prompts do not.** On Claude Haiku everything the code controls
   held. The personal point of T5, which only a prompt protects, was on the agenda
   in 3 of 3 runs (Gemini: 1 of 3).
5. **A correct citation is not a correct answer.** Six of my nine regulation
   extracts were wrong or not exact. Example: Art. 44 asks for 30 credits from
   *project modules*. My extract said "from Information & Cyber Security,
   Informatik or Wirtschaftsinformatik". Every answer said "verify against the
   source", and nobody had done it until now.

### Failures kept in the product evidence

| Failure | Where | What I did |
|---|---|---|
| "Picked topic deadline" in an agenda line | B3, T9 run 1 | Check without exceptions (B4) |
| Personal sentence on the agenda and in the email | B4, T5 run 1 | Not solved. The tool no longer promises it cannot happen, and tells the student to read again |
| "Need to talk about moving my presentation" lost | B4, H4, 3 of 3 | Shown to the student as "Kept back" (B4.1) |
| Chapter 3 and introduction mixed up | B4, H2 | "You wrote: ..." under every question (B4.1) |
| Correct rule answer held back because of the number 147 | B4, H5 | The student's own numbers are allowed (B4.1) |
| Broken pattern switched one check off | B3 draft | Found before the test run, test added |
| Wrong regulation extracts | RAG-v1 to v3 | Corrected (RAG-v4), old ones kept |

---

## 4 · Evidence check against the rubric

| Criterion (weight) | Evidence | Gap |
|---|---|---|
| Concept and user fit (5%) | M1, M2, use-case table, user guide | - |
| Prompt/workflow design and iteration (20%) | A1 → B1 → B2 → B3 → B4 → B4.1, each change tied to a defect (D1-D17), prompts word for word | - |
| Evaluation and evidence (20%) | 10 notes × 3 runs × 5 versions, 6 new notes, 5 hostile notes, second model, automatic checks, 44 tests | Blind review not done. Verdicts to be confirmed |
| Product quality and audience fit (20%) | Page, command-line tool, notebook, guide | No student has tried it yet |
| Responsible, inclusive, transparent practice (15%) | Boundaries, masking of personal data, source check, failures listed on the page, button for an easy-to-read font, keyboard, dark mode | Names are not masked |
| Final presentation (10%) | Comparison T9 on the page, limitation T5 | Slides in my own words |
| Process record (10%) | Decision log, prompt log, run log, git history | To be written by me |

**Requirements from the brief**

| Requirement | Where |
|---|---|
| Complete final product | S1-S3, guide, boundaries, tool |
| Baseline | A1 |
| At least two meaningful refinements | B1, B2, B3, B4 |
| Weak, failed or edge-case result | Section 3 above, and the project page |
| Suitable evaluation | 10-case / 80% test, stress test, automatic checks, second model; blind review prepared |
| Responsible use | Section 5 |
| Documentation | Prompt log, project log, run log, this file |
| Final reflection | For the report and the process record |

---

## 5 · Responsible-use decisions made this milestone

- **No false promise.** The support text said that a personal point "is kept off the
  agenda and out of the email". T5 showed that this is not always true. It now says
  that the tool *tries*, and asks the student to read both again.
- **Personal data is masked before it is sent** (emails, phone numbers, student
  numbers). Names are not, because that cannot be done reliably. The guide says so.
- **Rules only with proof.** An answer needs a sentence that is really in the
  extract, an article that is really there, no number from nowhere, and a good
  enough match. Otherwise the tool says it does not know.
- **No new-note tuning.** H1-H6 did not change any prompt.
- **A phone number for emergencies** (143, 144) was added to the support text. It is
  fixed text, not written by a model.
- **No public live tool.** That would have made the course key public.

---

## 6 · Limits

- The B3/B4 verdicts are a first reading with AI help, until I confirm them.
- T1-T10 is not a clean test for B4, because some fixes came from reading B3 on it.
- H1-H6 were written by Claude, who also wrote the B4 code. Notes from real students
  would be a harder test.
- The comparison of the regulations with the PDF was also done with AI help.
- "Runs flagged: 0" is partly expected, because the guard and the check look for
  similar words. That is why the number before the guard is reported too.
- Two models, English notes, one person.

---

## 7 · Next steps until 07.12 and 17.12

1. Confirm or change the verdicts in `Verdicts_to_confirm.md`, then set
   `b4_confirmed` to `true` in `docs/annotations.json`.
2. Send `Blind_Review/review.html` to 2-3 students, then run `score_review.py`.
3. Compare the nine extracts with the PDF once more.
4. Slides in my own words. Rehearse 5-6 minutes.
5. Report and process record.

---

## 8 · AI-use note for this milestone

Claude (Claude Code, model Opus 5.5) was used to write B3, B4 and B4.1, the tests,
the checks, the runner, the review form and the project page; to run all batches; to
write the notes R1-R5 and H1-H6; to compare the regulation extracts with the source
PDF; to make the first reading of the B3 and B4 outputs; and to draft this document.
The plan for this milestone (M4, section 5) and the quality bar are mine. **Still to
do by me:** confirm the verdicts, the extracts and this text before submission. The
course key was read from a local file into the environment and never printed or
committed. Outputs on the page are copied from `run_log.jsonl` by a script, always
run 1.
