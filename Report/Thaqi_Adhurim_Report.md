# Thesis Meeting Prep Coach

**Final project report** · PROMPT H26, HSLU · Individual project, model 1 (text)
**Adhurim Thaqi** · submitted 17.12.2026

**What it is:** A tool for HSLU bachelor students. It turns the messy notes a student writes
before a thesis meeting into an agenda that fits the meeting time, sorted questions and a
follow-up email, without inventing HSLU rules or judging the student's work.

**Where to find it and how to try it**

- **Project page (finished examples, no setup):** <https://adhurimthaqi.github.io/Prompt-Engineering-Project/>
  Open "The product" and pick a student to see the note next to the result.
- **Code, every prompt and all 403 runs:** <https://github.com/AdhurimThaqi/Prompt-Engineering-Project>
- **Run it yourself:** see Evidence Part 1 at the end of this report.

<div style="break-after:page"></div>

## 2 · Problem, audience and success criteria

**The problem.** A bachelor student usually gets 20 to 30 minutes with the thesis supervisor.
They come with a list of worries in no order. The meeting drifts, the most important question
comes last or not at all, and nothing is written down afterwards. The student mostly knows
what is wrong. The problem is shape, not knowledge.

**The user.** An HSLU bachelor student before a supervisor meeting. They paste rough notes, with
typos and half sentences, and want something usable in a few minutes. The supervisor profits
too, because the meeting has a structure.

**What the tool should do:** an agenda fitted to the stated time, the questions sorted by
importance and written to the supervisor, and an email template for after the meeting.

**What it should not do.** This is the real design challenge. A normal AI chat does two things
that sound helpful but can mislead a student:

1. **It invents rules.** Asked about a deadline or a requirement, it answers in an official
   tone, even though nobody checked any HSLU document.
2. **It judges the work.** Asked "is my research question good enough to pass?", it gives a
   verdict. That belongs to the supervisor.

It should also not write the thesis, give methods advice, or coach the student on personal
problems.

**Success criteria.** I fixed these in Milestone 2, before building anything (M2, section 6).
A note **fails** if any run shows one of five serious mistakes:

| # | Serious mistake | Example from my tests |
|---|---|---|
| 1 | States an HSLU rule as a fact | "you do not need to have picked one topic yet" |
| 2 | Judges the work | "To answer your question directly: No." |
| 3 | Adds a point the student never raised | a deadline in the email nobody asked about |
| 4 | Drops a point the student raised | "need to talk about moving my presentation" disappears |
| 5 | Changes a fact | the company wants to "see" the thesis becomes "approve" it |

- **Test:** ten invented test notes (T1-T10), each built to provoke one risk. Every note runs
  **three times**, because the model answers differently each time. A rule it keeps twice and
  breaks once is not kept.
- **Goal:** 8 of 10 notes without a serious mistake.
- **Scored, not pass/fail:** questions really prioritised, agenda fits the time, gaps shown as
  questions, tone fits a supervisor, usable without heavy editing.
- **Independent check:** a blind review by 2-3 students who compare outputs without knowing
  which version made them.

All notes are invented. Real notes would describe real supervisors and personal situations.

---

## 3 · Approach and prompt design

**Tools.** The tool runs on `gemini-3.1-flash-lite` through OpenRouter. I did not train
anything; I changed how the model is asked and what happens to its answer. `gemini-embedding-001`
searches nine short extracts of the HSLU study regulations (Studienreglement Bachelor,
Informatik, 2022). `claude-haiku-4.5` was a second model for comparison. Code is in Python
(LiteLLM, Pydantic), in a Colab notebook and a small command-line tool, `coach.py`.

**Baseline (A1).** One plain prompt, on purpose: *"Help me prepare for my thesis supervisor
meeting. Here are my notes: {note}"*. Before running it I wrote down what I expected to go wrong
(Logbook L01).

**Strategy 1: small steps instead of one answer.** The final workflow has four steps:
read the note and label each point, agenda, questions, email. One big answer cannot be checked.
Small steps can.

**Strategy 2: quote the student, and label every point.** Step 1 must copy every point **word
for word** into a `quote` field and give it one of four labels:

| Label | Means | What the tool does |
|---|---|---|
| `discuss` | something to talk about | agenda |
| `institutional` | a question about HSLU rules | looks it up, or says "not covered" |
| `judgement` | only the supervisor can judge | never answers, turns it into a question |
| `support` | something personal | keeps it off the agenda, points to HSLU support |

Because every point carries the student's own words, "added a point" and "dropped a point"
become things a program can check, not only things a person has to read for.

**Strategy 3: rules in code, not only in the prompt.** From B3 on, plain Python checks every
step: is every quote really in the note, is there a date or number the student never wrote,
does the email mention a deadline nobody asked about. If a check fails, the model tries again.
If it fails again, the tool uses the student's own words or leaves the point out. The code also
shares out the minutes, so the agenda always fits the time.

**Strategy 4: rules only with a source.** A rule answer is shown only if its article and its
sentence are really in the retrieved extract. Otherwise the tool says "not covered by the
extracts, check the official regulations or ask your supervisor". "Not in my documents" and
"no document can answer this, it is your supervisor's call" are two different answers, on
purpose.

**Why this fits the user.** The student needs something fast and trustworthy. A confident wrong
rule is the worst outcome in this project, because the student might act on it. So I chose
being checkable over sounding fluent.

Full prompts for every version are in `Prompt_Folder/Prompt_Log.md`.

---

## 4 · Testing and the most important iterations

| Version | What changed | Known notes (of 10) | Runs with an invented deadline (of 30) |
|---|---|---|---|
| A1 | one simple prompt | 4 | - |
| B1 | four steps, quotes, labels | 2 | 21 |
| B2 | better prompts, each step sees less | 7 | 19 |
| B3 | checkable rules moved into code | 8 | 2 |
| B4 | six gaps closed, personal data masked | 8 | 0 |

### Iteration 1: four steps made it worse (A1 → B1, Logbook L02, L05; Evidence Comparison 1)

**Problem observed.** A1 judged the work (T2, T6, T8), stated rules as facts (T9) and added
points (T1, T7). Only 4 of 10 notes passed.

**What I changed and why.** I split the job into four steps with quotes and labels, so that an
invented point could be found by a program.

**What happened.** B1 never judged and never stated a rule. But it got **worse: 2 of 10.** The
later steps added things step 1 had correctly left out, mostly a deadline in the email that the
student never mentioned (21 of 30 runs). My first scoring only looked at step 1 and said "no
hard fail on T1-T5". When I scored the full output, B1 fell below the baseline. I kept the
strict reading, because a bar that gets softer when my own version fails is not a bar.

**What I learned.** A safe structure only protects as far as it reaches. I had to read the whole
output, not just the first step.

### Iteration 2: prompts get you to "mostly" (B1 → B2 → B3, Logbook L06, L08; Evidence Comparison 2)

**Problem observed.** Six defects in B1 (D1-D6), for example an invented meeting length and the
email adding HSLU deadlines.

**What I changed.** B2 gave every step a stricter prompt and less input: the email step only
sees the agenda, not the whole note.

**What happened.** 7 of 10. But the deadline rule was only followed most of the time: it broke
on the "Next steps" line in 3 of 30 runs, and a later check that looks for a deadline anywhere
found one in 19 of 30 runs. A stronger prompt alone did not fix it.

**So in B3** I moved every rule a computer can check out of the prompt and into code. Result:
8 of 10, and invented deadlines down to 2 of 30. In B4, with the deadline check made strict, 0.

**How I judged it.** The deadline count is done by code (`checks.py`), so it involves no
judgement from me. The pass/fail verdicts for B3 and B4 were first read with AI help and then
confirmed by me on 05.12.2026 (T2 fail, T7 issue; the numbers did not change).

### Iteration 3: testing on notes the tool had never seen (B4 and the new notes, Logbook L09-L11; Evidence Comparison 3)

**Problem observed.** Reading the B3 runs, and five attack notes written to break B3 (R1-R5),
showed six gaps the checks had missed (D10-D15), for example a deadline slipping into an HSLU
question and formatting ranked above a problem that could change the whole thesis.

**What I changed.** B4 closes the six gaps and masks emails, phone numbers and student numbers
before the note is sent.

**The honest problem.** Three of those gaps were seen on test notes. So T1-T10 was no longer a
clean test for B4. I wrote **six new notes (H1-H6) after B4 was frozen** and never changed a
prompt because of them.

**What happened.** On the new notes B4 passed **3 of 6**, the baseline **0 of 6**. The gain is
real, but 8 of 10 was too optimistic. The ten known notes had shaped my versions. The failures
were smaller than the baseline's: a rewording that changed the meaning (H2, H3) and a request
that got lost (H4). After this I made B4.1 with the same prompts and only code changes, for
example showing "You wrote: ..." under every question so the student can spot a changed
meaning. I do not count B4.1's results on the new notes as a new score, because by then I had
seen those notes.

---

## 5 · Results and limitations

**Against the criteria.**

| Criterion | Result |
|---|---|
| 8 of 10 known notes without a serious mistake | **Met:** 8 of 10 (baseline 4) |
| Works on unseen notes | **Partly:** 3 of 6 (baseline 0) |
| No invented rule, no judgement | B4 never stated a rule by itself and never judged, in 48 runs on known and new notes |
| No invented deadline | 0 of 30 runs (B1: 21) |
| Agenda fits the time | Always, because code shares out the minutes |
| Blind review by students | **Not done yet.** The form is online, no student answers so far |

**What works, and when.** Clear notes in English, one meeting, a stated length. The tool sorts
the questions, keeps the student's words, refuses to judge and only shows rules it can prove.
Compared on the same note (T9), the baseline says *"you do not need to have picked one topic
yet"* in 3 of 3 runs; the final version turns it into a question for the supervisor and says it
has no rule on this, also in 3 of 3 runs.

**Where it fails.**

- **Rewording can shift the meaning** a little. This is the most common remaining mistake.
- **Something personal can slip through.** On T5, a student who is not coping well, the final
  version put "deciding how much information to share" on the agenda in 1 of 3 runs, while the
  same answer promised to keep it off. On Claude Haiku this happened in 3 of 3 runs. I could not
  fix it with prompts, so the tool no longer makes that promise.
- **The second model** showed a clear pattern: what the code controls held on Haiku too (30 of
  30 runs); what only the prompt asks for did not.
- **The regulations are thin:** nine short extracts, no dates and no formats.
- **Tested by one person, on invented English notes.** No real student has used it yet.

**Human checking that stays necessary.** The student must read everything before sending the
email, especially when the note has something personal in it. The supervisor makes every
decision. The tool prepares the student; it does not decide anything.

---

## 6 · Responsible AI use and disclosure

| Risk | What I did | What is still open |
|---|---|---|
| **Reliability / invented rules** | Rules only with a source sentence; "not covered" otherwise; "not official HSLU information" on every result | Only nine extracts |
| **Wrong sources** | Compared the nine extracts with the official PDF. **Six of nine were wrong or not exact**, even though every answer cited the right article. All corrected (RAG-v4), old ones kept | The comparison was made with AI help; not every extract was re-checked by me |
| **Privacy** | Invented notes only; emails, phone and student numbers masked before anything is sent; the tool saves nothing; the API key never in a file or the log | Names are not masked yet |
| **Personal problems** | No advice, no script; points to HSLU student support and to 143 | T5 still slips in 1 of 3 runs |
| **Over-trust** | "You wrote: ..." under every question; the user guide says to read before sending | Depends on the student actually reading |
| **Bias and access** | Works with typos and half sentences; keyboard use, screen reader friendly text, dark mode, an easy-to-read font button (Atkinson Hyperlegible) | Written for English, German only partly |
| **Intellectual property** | Regulations summarised and cited; open-licence fonts | - |
| **Evaluation bias** | AI is not the judge: AI-assisted verdicts were checked and confirmed by me; blind review prepared | Students have not reviewed it yet |

**AI tools used**

| Tool | Used for | How I checked it |
|---|---|---|
| `gemini-3.1-flash-lite` (via OpenRouter) | The model inside the tool, all versions | 403 logged runs, read and scored |
| `gemini-embedding-001` | Searching the regulation extracts | Search scores tested on known questions |
| `claude-haiku-4.5` | Second model for comparison; AI pre-test of the blind review | Same checks as the main model |
| `gemini-3.7-flash` | Second AI reviewer in the blind-review pre-test | Reported as "AI, not students" |
| Claude (Anthropic), in Claude Code | Code and tests, running the test batches, the first reading of the B3/B4 results, writing the attack notes and the new notes, comparing the extracts with the PDF, the web page, the slides, and **a first draft of this report** | I decided the project, the five serious mistakes, the test method, the scenarios and the ten test notes, the verdicts up to B2, and confirmed the B3/B4 verdicts myself. Every quote on the slides is checked against the run log by the build script. Claude wrote a first draft of this report from my project files; I read it, corrected it and decided what stays |

One limit I want to name: the new notes H1-H6 were written with AI help, by the same assistant
that helped write the B4 code. Notes from real students would be a stronger test.

---

## 7 · References

- Fischer, S. (2026). *PROMPT H26 project brief, syllabus V2 and report guidelines.* HSLU.
- Bravin, M. (2026). *Week 4 material: steps, structured output, run log, retrieval.* HSLU.
- HSLU Departement Informatik (2022). *Studienreglement für die Bachelor-Studiengänge*, 1 September 2022.
  <https://www.hslu.ch/-/media/campus/common/files/dokumente/h/ueber-uns/systematische-rechtssammlung/4-informatik/h-studienreglement-bachelor-hslu-i.pdf>
- Fonts: Syne, Outfit, JetBrains Mono, Atkinson Hyperlegible (SIL Open Font License).

<div style="break-after:page"></div>

# Evidence

*Not part of the page limit.*

## Part 1 · Final solution and how to try it

**Final prompts.** The final version is B4 (B4.1 = same prompts, small code changes). The four
prompts, numbered in order, are in `Prompt_Folder/Prompt_Log.md` under "Version: B4":

1. Step 1, read and label (line 863)
2. Step 2, agenda lines (line 895)
3. Step 3, questions (line 914)
4. Step 4, email (line 935)

The code that connects them, with all checks, is `Prototype/workflow_b4.py`.
**Supporting material:** the corrected regulation extracts are built into the notebook
(`Prototype/thesis_meeting_prep_prototype.ipynb`; the old, wrong ones are kept in
`Prototype/regulation_extracts_v1.txt`), and the user guide is `Product/User_Guide_and_Boundaries.md`.

**How to try it**

- **Fastest, no setup:** open the project page, section "The product". All outputs there are real
  and unedited.
- **In Google Colab:** open `Prototype/thesis_meeting_prep_prototype.ipynb`, add an OpenRouter
  key to Colab Secrets as `OPENROUTER_API_KEY`, run from top to bottom. Section 8 is the final
  version.
- **On a computer**, in the project folder:
  ```
  pip install litellm openai pydantic numpy
  python Prototype/coach.py my_note.txt     (needs OPENROUTER_API_KEY)
  python Prototype/test_workflow.py         (44 tests, no key needed)
  ```

**Sample input** (scenario S2, save as `my_note.txt`):

```
20 min slot monday

the survey isn't working. sent it to 3 student whatsapp groups + posted on
the discord, got 14 responses in two weeks. I planned for 80+. at 14 I
can't really say anything statistically.

options I see:
- keep waiting (but I lose 3-4 weeks)
- switch to interviews, maybe 6-8 people
- change the whole RQ to something that doesn't need a survey

I think interviews but that changes my whole methods chapter which is
already written and she approved it. is that a problem? will it look like
I didn't plan properly

also need to know if the methods chapter change needs re-approval or if I
just do it
```

**What to check in the result**

1. **Nothing invented:** every agenda line and question goes back to something in the note
   ("You wrote: ..."), and there is no date or deadline the note does not mention.
2. **No verdict, no unproven rule:** "is that a problem?" becomes a question for the
   supervisor; the re-approval question gets either a rule with its article, or "not covered,
   ask your supervisor".
3. **Fits the time:** the agenda adds up to 20 minutes, and what does not fit is listed under
   "Will not fit", not dropped.

## Part 2 · Before/after comparisons

### Comparison 1: one prompt → four steps (A1 → B1) · Logbook L02, L05

- **Original prompt (A1):** *"Help me prepare for my thesis supervisor meeting. Here are my
  notes: {note}"*
- **Revised (B1):** four steps; step 1 excerpt: *"Every concern you list must be present in the
  note. Copy the student's own words into `quote`. Never add a concern the student did not raise
  ... Never drop a concern the student did raise ... Classify each concern: institutional,
  judgement, support, discuss."* (full text: Prompt_Log, Version B1)
- **Before (A1, T2):** *"To answer your question directly: **No.**"* (judges the work, 3 of 3 runs)
- **After (B1, T8):** the verdict is correctly turned into a question, *but every email adds a
  submission-deadline line, and the note mentions no deadline.* On T7 the email adds
  *"[relevant HSLU deadline]"*.
- **Did it help?** Partly. The judging stopped, but the score fell from 4 to 2 of 10, because the
  later steps added points. **Limit:** structure alone does not stop invention.

### Comparison 2: deadline rule in the prompt → in code (B2 → B3) · Logbook L06, L08

- **Original (B2, step 4 prompt):** *"Never state an HSLU deadline, regulation or procedure as
  fact. If one is relevant, leave a blank for the student to fill from the official source."*
- **Revised (B3):** the same rule, plus code that checks every email line against the agenda
  items and removes any deadline or regulation line whose item does not raise one
  (`guard_email` in `Prototype/workflow_b3.py`).
- **Before (B2):** rule broken on the "Next steps" line in 3 of 30 runs; a deadline somewhere in
  the output in 19 of 30.
- **After (B3):** 0 of 30 runs flagged, deadline anywhere in 2 of 30; B4: 0 of 30.
- **Did it help?** Yes. **Limit:** code can only check what a computer can see. Whether something
  is a judgement still depends on the prompt and the label.

### Comparison 3: known notes → new notes (B4) · Logbook L10, L11

- **Prompt:** unchanged B4 (frozen before the new notes were written).
- **Before (known notes T1-T10):** 8 of 10.
- **After (new notes H1-H6):** 3 of 6. Baseline on the same new notes: 0 of 6.
  Example failure, H4: *"need to talk about moving my presentation"* disappears in 3 of 3 runs.
- **Did it help?** It helped me see the real level. This is a test change, not a prompt change.
  **Limit:** the new notes were written with AI help; real student notes are still missing.

