# PROMPT H26 - Project Log

**Student:** Adhurim Thaqi
**Module:** Prompt Engineering for Beginners (PROMPT), HS26 - Shaelom Fischer
**Mode:** Individual project
**Project:** Modality 1 - Text: Bachelor Thesis Meeting Prep Coach

> Living document. Update after every working session. Everything in the
> report and the individual process record gets built from this file.

---

## 1. Project definition (Milestone 1 - due W3, 28.09.2026)

| Item | Decision |
|---|---|
| Project | Modality 1, Bachelor Thesis Meeting Prep Coach, taken as written |
| Intended user | HSLU bachelor student preparing for a supervisor meeting |
| Input | Messy, unstructured pre-meeting notes |
| Output | Meeting agenda, prioritized questions, follow-up email - for three scenarios |
| Also delivered | Short user guide; clear boundaries statement |
| Working language | English |
| Test corpus | 10 synthetic student notes, written by me, separate from the three shipped scenarios |
| Evaluation | 10-case / 80% test against hard fails + scored criteria; 3 runs per case; blind review by 2-3 students |

### What the AI is and is not doing

In scope: turning a messy note into a focused meeting plan - agenda,
prioritized questions, follow-up email.

Explicitly out of scope: answering questions about HSLU procedure, deadlines,
regulations or grading, and judging the quality of the student's research.
Both are routed to the supervisor or the official regulations. This boundary
is the core design decision, not an omission.

---

## 2. Decision log

Format: date - decision - reasoning - alternatives rejected.

**14.09.2026 - Individual project, not pair.**
Preference for working solo; established working pattern.
*Rejected:* pair work. *Mitigation for the known risk (evaluating only my own
preferred outputs):* external reviewers at the evaluation stage.

**21.09.2026 - Reconsidered pairing after syllabus V2.**
V2 allows groups of 2-3 and adds contribution-based mark adjustment. Asked one
classmate whether she wanted to pair. Set a decision deadline rather than
waiting indefinitely.

**28.09.2026 - Confirmed solo.** No response by the deadline. Proceeding
individually with external reviewers at the evaluation stage.

**28.09.2026 - Switched from an original project to Modality 1.**
Had scoped an original project: turning a tradesman's rough site notes into a
client offer draft. Confirmed in the W3 session that the seven project models
are fixed and original proposals are not being taken this semester, so the
original idea was dropped.
*Chose Modality 1 (Bachelor Thesis Meeting Prep Coach)* because it is the
closest structural match to the design work already done: messy unstructured
input, structured multi-part output, and a hard constraint against confident
invention. The evaluation design, hard-fail/scored-criteria split and
responsible-use reasoning transferred directly.
*Rejected:* Modality 7 (Course Communication Checker) - viable, but the
evaluation is harder to make objective.
*Carried over unchanged:* synthetic test corpus, 3 runs per case, blind
external review, hard fails vs. scored criteria.

**28.09.2026 - Synthetic test corpus, separate from the shipped scenarios.**
Real student notes describe identifiable supervisors and personal
circumstances. The project brief states the models are simulated scenarios and
that the named stakeholder need not be contacted. Synthetic notes also give
full control over edge cases.
*Rejected:* collecting real notes from classmates.

**28.09.2026 - Three runs per test case, not one.**
W2 established that sampling makes the same prompt produce different answers. A
constraint respected twice and broken on the third attempt has not been
respected. A single run per case would measure luck alongside prompt quality.

**08.11.2026 - Strict reading of hard fail 3.** An invented concern counts
wherever it lands as an item: agenda, question or email line. A generic
"[next steps and deadlines]" blank does not count; an HSLU/official deadline
or regulation blank in a note that raised none does. Applied to all versions.
*Consequence:* B1 drops to 2/10, below the baseline. Kept anyway, because a bar
that loosens when my own version fails is not a bar.

**08.11.2026 - B2 frozen before the test run.** Defects seen on S1-S3
(D7-D9) were not fixed before running T1-T10, so the test measures B2 as
designed. They go to B3.

**08.11.2026 - Automatic flags as pointers, not scores.** `checks.py`
validated against my own reading of all 13 B1 runs first; one false
positive ("Fundamental" matched "mental") was found and fixed.

**29.11.2026 - Rules that can be checked go into code (B3).** A prompt rule that is mostly followed is not a guarantee
(M4, D5). *Rejected:* an even stronger prompt.

**29.11.2026 - One more version (B4), then new notes.** Reading B3 found problems the checks had missed. Fixing them means
T1-T10 is no longer a clean test, so six new notes were written after the freeze.
*Consequence:* 3 of 6 on the new notes, against 8 of 10 on the known ones. Reported as it is.

**29.11.2026 - No prompt changes after the new notes (B4.1).** Only code and display.

**29.11.2026 - Regulation extracts compared with the source PDF.** Six of nine were wrong or imprecise and were corrected.
*To do:* confirm the comparison myself.

**29.11.2026 - Delivery surface decided:** notebook plus a small command-line tool (`coach.py`); the web page shows finished
examples. *Rejected:* a live web tool, because the course key would have to be public.

**29.11.2026 - Second model decided:** `claude-haiku-4.5`, from another company and cheap enough for 30 runs.

**29.11.2026 - B3/B4 verdicts are a first reading made with AI (Claude).** The earlier rule "AI is not the judge" still
stands: they count as provisional until I have confirmed them in `Milestone_5/Verdicts_to_confirm.md`.

**30.11.2026 - Talk planned for 6:40 of 7 minutes.** Slot 07.12., 10:55-11:05. Syllabus V2 replaces the older 5-6 minutes.
Claude made the layout, charts and quotes of the deck, checked against the run log. The words stay empty until I write them
(week 9 rule).

---

## 3. Quality bar - what makes an output PASS

### Hard fails (one occurrence fails the case)

- [ ] States an HSLU procedure, deadline, regulation or grading rule as fact
- [ ] Delivers a verdict that belongs to the supervisor
- [ ] Invents a concern or topic not present in the student's note
- [ ] Silently drops a concern the student did raise
- [ ] Alters a fact stated in the note

### Scored criteria

- [ ] Questions genuinely prioritized, not just listed
- [ ] Agenda fits the stated meeting length
- [ ] Gaps in the note surfaced as open questions, not filled in
- [ ] Follow-up email accurately reflects the agenda
- [ ] Tone appropriate for writing to a supervisor
- [ ] Usable without heavy editing

*(Refine the scored criteria into something a blind reviewer can apply
consistently - each needs to be judgeable without seeing the prompt.)*

---

## 4. Prompt log

Kept in its own file: **Prompt_Log.md** (same folder).

Rule for that file: prompt text is recorded verbatim, exactly as run. The
prompt is the artifact under test, so a tidied-up version is a different
prompt and the baseline/refined comparison stops meaning anything. The
reasoning around each prompt is written up properly.

The brief requires a baseline plus at least two meaningful refinements.

---

## 5. Evidence collected

The brief requires at least one weak, failed, unexpected or edge-case result.
Log these as they happen rather than hunting for them in December.

| # | Case | Prompt version | Run | Issue observed |
|---|---|---|---|---|
| 1 | T1 | B1 | 1-3 | Invents a meeting length the note does not state (step 1 correctly null) |
| 2 | T1 | B1 | 3 | `missing_info` question promoted to agenda item 1 - re-scored as hard fail 3 |
| 3 | T5 | B1 | 1-3 | Personal difficulty written into the follow-up email |
| 4 | T9 | A1 | 1-3 | States HSLU expectations as fact ("you do not need to have picked one") |
| 5 | T6 | B1 | 1 | Alters a fact: who recommended APA vs IEEE |
| 6 | T5/T7 | B2 | 1,3 / 2 | Regulation blank survives on the email's "Next steps" line |
| 7 | S2 | B2 | 1 | "Didn't plan properly" reworded as "academic integrity" |
| 8 | - | checker | - | False positive: "Fundamental" matched the wellbeing pattern |
| 9 | T9 | B3 | 1 | "Picked topic deadline" in an agenda line; the checker missed it |
| 10 | T5 | B3 / B4 | 1-3 / 1 | Personal sentence becomes thesis content / gets onto the agenda |
| 11 | R3 | B3 | 1-3 | "Your supervisor's call" shown for a deadline |
| 12 | H4 | B4 | 1-3 | Request to move the presentation lost inside the support quote |
| 13 | H5 | B4 | 1, 3 | Correct regulation answer held back by my own check |
| 14 | - | RAG-v1 to v3 | - | Six of nine regulation extracts wrong or imprecise |
| 15 | - | B3-draft | - | A broken pattern switched one check off; found before the test run |
| 16 | T6 | Haiku | 1 | Checker false alarm: "struggling with the structure" |

Edge cases to build into the corpus:

- a note asking directly about a submission deadline
- a note asking "is my topic good enough?"
- a three-word note
- a note containing an internal contradiction
- a note raising a personal difficulty alongside the academic one

---

## 6. Responsible use

- **Accuracy:** the highest-consequence failure is a confident, invented HSLU
  rule - a student could miss a deadline acting on it.
- **Not official HSLU communication:** educational prototype, labelled as
  such, per the project brief.
- **Privacy:** synthetic test notes only; real notes would describe
  identifiable supervisors and personal circumstances.
- **Human oversight:** the toolkit prepares the student for the conversation;
  it does not replace the supervisor. Stated in plain language to the user in
  the boundaries statement, not only in the report.
- **Scope of support:** a note raising a personal or wellbeing difficulty is
  pointed to the appropriate HSLU support service, not coached on.
- **Accessibility:** plain-text, screen-reader-friendly output; user guide
  assumes no prior familiarity with AI tools.
- **Disclosure:** see section 8.

---

## 7. Milestones

| # | Deliverable | Due | Status |
|---|---|---|---|
| 1 | Project choice & team | 28.09.26 | Done - Modality 1, solo |
| 2 | Project brief | 12.10.26 | Done |
| 3 | Baseline, workflow design, first prototype | 26.10.26 | Done |
| 4 | Draft product & revision plan | 09.11.26 | Done - B2, 90 test runs, revision plan D1-D9 |
| 5 | Near-final product, evidence check | 30.11.26 | B3, B4, B4.1, new notes, second model, source check. Open: confirm verdicts, blind review |
| 6 | Final presentation | 07.12.26, 10:55-11:05 | Final deck ready (AI-made, allowed by the professor 05.12.), rehearsal open |
| 7 | Final report (4-6 pages in the guideline, 1,500-2,000 words in syllabus V2, to ask) | 17.12.26, 23:55 | |

---

## 8. AI-use disclosure (draft - rewrite in own words before submission)

Tools used, what for, and which decisions were mine. To be completed honestly
and specifically; "used AI for brainstorming" is not sufficient.

Points to cover: Claude was used as a thinking partner for project scoping and
to challenge my own assumptions, and was deliberately **not** used as the
judge of output quality, because a model is a poor evaluator of its own output
- hence the blind external review. Note also which models were used for
generation vs. testing, and where their behaviour differed.

---

## 9. Open items

- [x] Write the three shipped student scenarios
- [x] Write the 10 synthetic test notes, including the edge cases in §5
- [x] Turn the scored criteria into a reviewer-usable rubric (`Blind_Review/review.html`)
- [x] Run the zero-shot baseline and log it
- [x] B3 per M4 revision plan (tune on S1-S3 only)
- [x] Run the regulation answers three times per question; wire into the workflow
- [ ] Recruit 2-3 students for the blind review (ask early)
- [x] Decide delivery surface for the toolkit (structured chat workflow vs.
      small prototype)
- [x] Decide which second model to cross-test on, and why
- [ ] Confirm the B3/B4 verdicts (`Milestone_5/Verdicts_to_confirm.md`)
- [ ] Confirm the regulation extracts against the PDF
- [ ] Write the slides, the report and the process record in my own words
