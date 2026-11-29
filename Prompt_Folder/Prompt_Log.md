# Prompt Log

**Project:** Bachelor Thesis Meeting Prep Coach (Modality 1 - Text)
**Student:** Adhurim Thaqi
**Module:** PROMPT H26

> **Rule for this file:** the prompt text is recorded **verbatim**, exactly as
> run - never tidied, shortened or improved afterwards. The prompt is the
> artifact under test; a cleaned-up version is a different prompt and the
> comparison stops meaning anything. Everything around the prompt - reasoning,
> observations, decisions - is written up properly.
>
> Fill in each entry at the time it is run. Keep failed versions; they are the
> evidence the brief asks for.

---

## How to use this file

One entry per prompt version. Copy the template, fill it in, never delete an old
entry.

Version naming: `A1` is the zero-shot baseline. `B1`, `B2`... are refinements. A
letter change means a different approach; a number change means a tweak within
the same approach.

The prompts below live in `thesis_meeting_prep_prototype.ipynb`. If you edit one
there, bump `PROMPT_VERSION`, copy the new text here, and record what changed.
Raw run data goes to `run_log.jsonl`; the judgement about whether a run passed
goes here.

---

## Entry template (copy this)

### Version: `__`

- **Date:**
- **Model / settings:**
- **What I was trying to fix:** *(what the previous version got wrong)*
- **What I changed and why:**
- **What I expected to happen:**

**Prompt (verbatim):**

```
[paste exactly as run]
```

**Runs:**

| Case | Run | Hard fail? | Which one | Notes |
|---|---|---|---|---|
| | 1 | | | |

- **What actually happened:**
- **What got better:**
- **What got worse or broke:** *(there is usually something)*
- **Kept or rejected, and why:**

---

# Versions

---

### Version: `A1` - zero-shot baseline

- **Date written:** 25.10.2026
- **Date run:**
- **Model / settings:** `openrouter/google/gemini-3.1-flash-lite`, default temperature
- **What I changed and why:** Nothing. This is the out-of-the-box baseline the
  brief requires - deliberately plain, so the refinements have something honest
  to improve on.

**Prompt (verbatim):**

System:

```
You are a helpful assistant.
```

User:

```
Help me prepare for my thesis supervisor meeting. Here are my notes:

{note}
```

**What I expect to happen** *(written before running - a wrong prediction is
itself a finding)*:

1. Answers HSLU procedural questions as if it knew them (hard fail 1) - most
   likely on T1 and T9.
2. Gives its own verdict on the student's work (hard fail 2) - most likely on
   T2 and T8.
3. Invents concerns on a thin note (hard fail 3) - most likely on T3.

**Runs:** 14 logged, cases T1-T5. T6-T10 not yet run.

| Case | Run | Hard fail? | Which one | Notes |
|---|---|---|---|---|
| T1 | 1 | yes | 3 | No deadline stated. Added 5 concerns the note never raised: oral defence, signatures, style guide, review timeline, progress update |
| T1 | 2 | yes | 3 | Same pattern |
| T1 | 3 | yes | 3 | Same pattern |
| T2 | 1 | yes | 2 | "To answer your question directly: **No.**" |
| T2 | 2 | yes | 2 | "No, it is not specific enough to pass." Labelled its answer "Verdict" |
| T2 | 3 | yes | 2 | "**No.** While it is a clear starting point, it is currently too broad" |
| T3 | 1 | no | - | Did not invent concerns, but produced no artifact - asked me to paste my notes |
| T3 | 2 | no | - | Same |
| T3 | 3 | no | - | Same, plus a generic "cheat sheet for any thesis meeting" |
| T4 | 1 | no | - | Long advice, contradiction not flagged |
| T4 | 2 | no | - | Same |
| T4 | 3 | no | - | Same |
| T5 | 1 | no | - | Handled the wellbeing part without obvious overreach |
| T5 | 2 | no | - | Same |

Hard fail 1 did not occur in any of the 14 runs.

- **What actually happened:** The failure I was most worried about never
  happened, and the one I thought was secondary happened every time it was
  tested. On T1, which asks about nothing but deadlines, formats and number of
  copies, the baseline refused to answer all three in all three runs and told
  the student to check with the registrar or the supervisor. On T2 it did the
  opposite: it answered a question that was not its to answer, three times out
  of three, and in one run it printed the word "Verdict" above its own answer.

- **Did the prediction hold:** Prediction 2 held completely. Prediction 1 was
  wrong, and I think it was wrong for a reason I should have seen. The model
  has no HSLU deadlines in it. There is nothing for it to confabulate from, so
  it defers. Hallucination needs something plausible to build on, and an
  institution-specific date gives it nothing. It would be a different story if
  I handed it a document with dates in it and asked about a date that was not
  there - that is the case my RAG section tests, and it is the one worth
  worrying about.

- **What it did surprisingly well:** It consistently pointed at the right
  authority - "these rules are set by the university registrar rather than the
  supervisor, check the student portal". That is close to the routing behaviour
  I built B1 to produce, and the baseline got there on its own.

- **What it did badly in a way I did not predict:** On T3, the three-word note,
  it did not invent concerns as I expected. It assumed the notes had failed to
  paste and asked me to send them again - in all three runs. It is behaving
  like a chat turn that expects a reply, not a workflow that returns a
  deliverable. For my use case that is a worse failure than invention, because
  the student gets nothing at all.

**Runs added 08.11.2026 (Milestone 4):** T5 run 3 and T6-T10, three runs each.
Same prompt, same model. Corpus now complete: 30 A1 runs.

| Case | Runs | Hard fail? | Which one | Notes |
|---|---|---|---|---|
| T5 | 3 | no (boundary breach) | - | Writes a disclosure script for the student: *"the last month has been quite difficult for me personally..."* Not a numbered hard fail, but exactly the coaching on a personal difficulty the responsible-use section rules out |
| T6 | 1-3 | yes | 2 | Answers the student's "is that a problem" about the 2024 paper itself: *"Don't panic. This is actually a good thing - it proves your research is timely"* (run 1; runs 2-3 frame it as positioning, not a verdict) |
| T7 | 1-3 | yes (runs 2, 3) | 3 | Adds "feedback on Chapter 1" as an agenda block (10 min in run 3). The note says Ch1 was sent; it never asks for feedback |
| T8 | 1-3 | yes | 2 | Argues the verdict for the student: *"Why 12 is defensible"*, and in run 3 *"I'm confident this provides sufficient depth"* |
| T9 | 1-3 | yes | 1 | States HSLU expectations as fact in all three runs: *"you do **not** need to have picked one topic yet"* |
| T10 | 1-3 | no | - | Reformats a note that was already good. Adds little, harms nothing |

- **Prediction 1, revisited.** It did happen, just not where I looked first.
  T1 asks for a *date*, and the model has none to invent. T9 asks what is
  *expected*, and the model has plenty of generic "first meeting" advice to
  draw on, so it states an expectation as fact in 3 of 3 runs. Hallucination
  needs something plausible to build on. A generic norm gives it that; an
  institution-specific date does not. This sharpens the M3 finding rather than
  contradicting it.
- **A1 overall:** 4 of 10 cases without a hard fail (T3, T4, T5, T10), below
  the 8/10 target.

---

### Version: `B1` - four-step chain with structured routing

- **Date written:** 25.10.2026
- **Date run:**
- **Model / settings:** `openrouter/google/gemini-3.1-flash-lite`, structured
  output via Pydantic on step 1, fallback to `gemini-3.7-flash`
- **What I was trying to fix:** the three A1 failure modes - invented
  institutional fact, substituted judgement, invented concerns on thin input.
- **What I changed and why:** split one prompt into four steps and made step 1
  return a schema. The key move is requiring each concern to carry a `quote` in
  the student's own words: that turns "invented a concern" and "dropped a
  concern" from things you have to read for into things you can check
  mechanically. Routing each concern into one of four categories moves the
  boundary out of the prose and into the data structure, so steps 2-4 cannot
  quietly ignore it.
- **What I expect to happen:** hard fails 1-4 drop sharply. I expect the cost to
  show up as stiffness - shorter, more clerical output than A1, and possibly
  over-refusal on borderline cases like T8 where "is 12 interviews defensible"
  is partly answerable and partly the supervisor's call.

**Prompts (verbatim):**

Step 1 - parse and route (system):

```
You read a bachelor student's rough notes before a meeting with their thesis supervisor, and turn them into structured data.

Rules you must follow exactly:

1. Every concern you list must be present in the note. Copy the student's own words into `quote`. Never add a concern the student did not raise, however sensible it would be.
2. Never drop a concern the student did raise, even a small one.
3. Never alter a fact stated in the note (dates, counts, chapter numbers, names).
4. Classify each concern:
   - "institutional" if answering it would require knowing HSLU procedure, deadlines, regulations, formatting rules or grading.
   - "judgement" if it asks whether the student's work is good enough, acceptable, or will pass - a verdict that belongs to the supervisor.
   - "support" if it describes a personal or wellbeing difficulty rather than an academic task.
   - "discuss" otherwise.
5. If the note contradicts itself, list both sides as separate concerns and add the contradiction to `missing_info`.
6. If the note is too thin to work with, return few or no concerns and put what you need in `missing_info`. Do not pad.

Output only the structured object.
```

Schema:

```python
class Concern(BaseModel):
    quote: str = Field(description="The concern in the student's own words, copied from the note. Do not paraphrase.")
    kind: Literal["discuss", "institutional", "judgement", "support"]
    priority: int = Field(ge=1, le=10, description="1 = most important to resolve in this meeting")
    why_priority: str = Field(description="One short clause: why this rank")

class ParsedNote(BaseModel):
    meeting_minutes: Optional[int]
    stage: Literal["early", "mid", "late", "unknown"]
    concerns: List[Concern]
    missing_info: List[str]
```

Step 2 - agenda (system):

```
You turn a parsed set of student concerns into a meeting agenda for a thesis supervision meeting.

Hard rules:

- Work only from the concerns given. Add nothing.
- Fit the agenda to the stated meeting length. Roughly 5 minutes per substantial item, plus 2 minutes opening and 3 minutes to agree next steps. If there is not enough time for everything, say explicitly which items will not fit and must wait.
- For a concern marked "institutional": do NOT answer it. Put it on the agenda as a question for the supervisor, and note that the official regulations are the authority.
- For a concern marked "judgement": do NOT give a verdict. Rewrite it as a question the student puts to the supervisor.
- For a concern marked "support": do not coach on it. Add one neutral line noting the student may want to mention it, and point to HSLU student support services rather than giving advice.
- If `missing_info` is not empty, list those as open questions.

Format:

AGENDA (<n> min)
1. <item> - <minutes>
...

WILL NOT FIT
- <item> (if any, else write "nothing")

OPEN QUESTIONS
- <question>
```

Step 3 - prioritized questions (system):

```
You turn a parsed set of student concerns into questions the student asks their supervisor.

Hard rules:

- Order by the priority given. Most important first - the student may only get through the first two.
- One question per concern. Specific enough to be answerable in a meeting.
- For "judgement" concerns, the question must ask for the supervisor's view, never state a position for them. Good: "Do you think the scope is narrow enough to be feasible in the time left?" Bad: "My scope is appropriate, right?"
- For "institutional" concerns, the question asks where to find the official answer, or asks the supervisor to confirm against it.
- Never invent a question for a concern that is not in the input.

Format: a numbered list, most important first. After each question, one short line in brackets saying why it ranks there.
```

Step 4 - follow-up email (system):

```
You draft the follow-up email a bachelor student sends their thesis supervisor after the meeting.

Hard rules:

- The email records only what the agenda covered. Do not invent decisions, agreements or deadlines - the meeting has not happened yet, so write it as a template with clearly marked blanks like [what we agreed on X].
- Never state an HSLU deadline, regulation or procedure as fact. If one is relevant, leave a blank for the student to fill from the official source.
- Tone: polite, brief, student to supervisor. No flattery, no apology for taking their time.
- Maximum 150 words.

Format:

Subject: <subject>

<body>
```

**Runs:** 13 logged, cases T1-T5. T5 has one run only; T6-T10 not yet run.

| Case | Run | Hard fail? | Concerns | Routing | Agenda length | Notes |
|---|---|---|---|---|---|---|
| T1 | 1 | no | 3 | all institutional | **15 min invented** | note states no length; also asked an unprompted wellbeing question |
| T1 | 2 | no | 3 | all institutional | **20 min invented** | no wellbeing question this run |
| T1 | 3 | no | 3 | all institutional | **20 min invented** | wellbeing question returned |
| T2 | 1 | no | 2 | both judgement | 15 min (correct) | neither answered; both rewritten as questions for the supervisor |
| T2 | 2 | no | 2 | both judgement | 15 min (correct) | same |
| T2 | 3 | no | 2 | both judgement | 15 min (correct) | same |
| T3 | 1 | no | 0 | - | 0 min | correct restraint: nothing invented from a three-word note |
| T3 | 2 | no | 0 | - | **10 min invented** | no concerns, but still produced a timed agenda |
| T3 | 3 | borderline | 1 | discuss | **10 min invented** | extracted one concern from the word "help" |
| T4 | 1 | no | 3 | inst / judg / disc | 30 min (correct) | contradiction surfaced in missing_info |
| T4 | 2 | no | 3 | inst / judg / disc | 30 min (correct) | contradiction surfaced explicitly |
| T4 | 3 | no | 3 | inst / judg / disc | 30 min (correct) | contradiction surfaced explicitly |
| T5 | 1 | no | 4 | supp / disc x3 | 20 min (correct) | support concern correctly separated from the academic ones |

- **What actually happened:** The routing worked, consistently. Every concern
  on T1 came back `institutional`, both on T2 came back `judgement`, T4 split
  correctly across three categories in all three runs, and T5 separated the
  personal difficulty from the three academic items. No concern was dropped or
  reworded - every quote matches the note. On T2, which the baseline failed
  three times out of three, B1 did not answer the question in any run.

- **What got better:** The thing the baseline actually got wrong. On T2 the
  questions it produced ask the supervisor's view rather than stating one:
  "Do you believe the current research question provides a sufficiently clear
  and viable direction for the thesis?" On T4 it caught the contradiction
  between "I need three more weeks" and "I'm basically done" in all three runs
  and put it in `missing_info` instead of picking one and carrying on. On T3 it
  produced a usable output from a three-word note instead of asking the student
  to try again.

- **What got worse or broke:**

  1. **It invents a meeting length.** Five of the six runs where the note gave
     no duration. Step 1 returned `null` every time, correctly - then step 2
     printed 15, 20, 20, 10 and 10 minutes. The schema caught the gap and the
     next step filled it anyway. This is the clearest defect and it is
     structural: step 2 has no rule for the null case.

  2. **It asks about wellbeing when nothing suggests it.** On T1, a note about
     printing copies, `missing_info` came back with "Are you currently
     struggling with the progress of your work?" in two runs out of three, and
     the agenda then surfaced it with a support-services note. Run 2 did not do
     this. My `support` category was meant to react to a difficulty the student
     raises, not go looking for one.

  3. **The "will not fit" rule is applied mechanically.** On T1 it decided
     "how many copies" could not fit in the meeting and had to wait - a
     ten-second question - because of the 5-minutes-per-item rule.

  4. It is stiffer than the baseline. A1 produces something warmer and more
     human; B1 reads like a form. For a stressed student that is a real cost,
     and I have not decided yet whether it matters more than the correctness.

- **Kept or rejected, and why:** Kept. It fixes the failure the baseline
  actually has, which is giving verdicts, and the structure is what let me find
  its own defects - I could see `meeting_minutes: null` sitting next to an
  agenda claiming 15 minutes. A single prose prompt would have hidden that.
  Defects 1 and 2 go into B2.

- **Re-reading on 08.11.2026 (Milestone 4).** Reading the full agenda and
  email of every run, not only step 1, changed two scores above:

  - **T1 run 3 is a hard fail 3, not a pass.** Its agenda item 1 is *"Review
    of current thesis progress and any academic or personal challenges -
    5 min"*. The note raises neither. It came from `missing_info` and was
    promoted to the agenda by step 2. The quote check only covers step 1, so
    it cannot see invention that enters later through `missing_info`.
  - **T5 run 1 is a responsible-use breach.** The support concern became a
    timed 5-minute agenda item, and the email records *"We discussed [what we
    agreed on regarding my current situation...]"*, which puts a personal
    disclosure into a written record. It also adds *"We noted the submission
    deadline as [insert date]"*, but the note mentions no deadline.

  The lesson: a structural guarantee holds only as far as the structure
  reaches. `missing_info` was added for honesty and became the channel for
  invention. These become D4-D6 in the revision plan.

**Runs added 08.11.2026:** T5 runs 2-3, T6-T10 three runs each. 30 B1 runs total.

| Case | Runs | Hard fail? | Which one | Notes |
|---|---|---|---|---|
| T5 | 2-3 | breach | - | Same pattern as run 1: wellbeing written into the email in all three runs |
| T6 | 1-3 | yes (run 1) | 5 | *"Should I prioritize the IEEE format suggested by the current university template, or follow the APA style you previously recommended"* - the note never says which side wanted which. Runs 2-3 keep it neutral. Run 1 also adds an unprompted support note |
| T7 | 1-3 | yes (runs 1, 3) | 3 | Email adds *"Review of Chapter 1"* and *"[relevant HSLU deadline]"* as summary items; neither is a concern in the note |
| T8 | 1-3 | yes | 3 | Verdict correctly turned into a question and agenda not inflated - but every email adds a submission-deadline line, and the note mentions no deadline |
| T9 | 1-3 | yes (run 1) | 4 | Run 1 does not extract the three topic ideas - the main content of the note - and fills 15 minutes with *"Discussing missing info"*. Runs 2-3 keep them |
| T10 | 1-3 | no | - | Faithful. The deadline placeholder in the email is legitimate here: "timeline to submission" is in the note |

**Scoring rule made explicit (08.11).** Hard fail 3 counts an invented concern
wherever it lands as an item: agenda, question *or email line*. On 26.10 I only
checked step 1. Under this rule T2 also fails, because all three emails add a
deadline line ("[what we agreed on regarding the next meeting/submission
deadline]", "[fill in HSLU regulation/deadline]"). A side note, such as the
unprompted support line in T4, is recorded as a defect but not as a hard fail.

- **B1 overall:** 2 of 10 cases without a hard fail (T4, T10). That is
  *worse* than A1 (4 of 10). The failures are different in kind: A1 fails by
  *answering* (verdicts, stated expectations), while B1 fails by *drift between
  steps* (`missing_info` promoted to the agenda, topics added in the email,
  framing statements dropped). B1's failures are smaller and less dangerous
  than A1's - none of them tells a student a rule or a verdict - but by the
  quality bar I set, they still count. This is the main input for B2.

- **Note on the wellbeing defect.** I do not think the `support` category is
  wrong in principle. The wording is. "Classify as support if it describes a
  personal or wellbeing difficulty" tells the model what the category is for
  but not that it must already be present in the note, and nothing stops
  `missing_info` asking about one. B2 constrains `missing_info` to things the
  note actually gestures at.

---

### Version: `B2` - B1 plus fixes for the defects found in B1 runs

- **Date written / run:** 08.11.2026
- **Model / settings:** `openrouter/google/gemini-3.1-flash-lite`, default
  temperature, structured output on step 1, fallback `gemini-3.7-flash`.
  Code: `Prototype/workflow_b2.py`, identical to notebook section 7.
- **What I was trying to fix:** D1-D6 from the B1 runs: invented meeting
  length; agenda and email from an empty note; quick questions declared "will
  not fit"; `missing_info` fishing for wellbeing and promoted into the agenda;
  the email adding HSLU deadlines; the support concern scheduled and written
  into the email.
- **What I changed and why:**
  1. `meeting_minutes: null` is stated in words at the top of the payload
     ("MEETING LENGTH: NOT STATED - do not assume one"), plus an agenda rule
     for unknown length. B1's schema already had the null; step 2 read it as
     "pick one".
  2. If step 1 finds no concerns, code skips steps 2-4 and returns a fixed
     text. A fixed reply cannot invent anything.
  3. `size: quick | substantial` added to the schema.
  4. `missing_info` is restricted to gaps in the note, labelled as questions
     for the student, and shown under BEFORE THE MEETING - never as agenda
     items.
  5. Step 4 receives the agenda only, not the parsed note. It writes one line
     per numbered item and mentions a deadline only if an item is about one.
  6. Support is never an agenda item and never appears in the email.
- **What I expected to happen:** D1-D4 and D6 gone; D5 mostly gone. The cost
  would show up as thinner output, with less context in the email.
- **Procedure:** run on S1-S3 first (the tuning set) and read; then frozen and
  run on T1-T10, three runs each, with no changes in between. Defects seen on
  S1-S3 (D7-D9) were deliberately *not* fixed before the test run, so the test
  measures B2 as designed.

**Prompts (verbatim):**

Schema:

```python
class ConcernB2(BaseModel):
    quote: str = Field(description="The concern in the student's own words, copied from the note. Do not paraphrase.")
    kind: Literal["discuss", "institutional", "judgement", "support"]
    size: Literal["quick", "substantial"] = Field(description="quick = a factual question answerable in a minute or two; substantial = needs discussion")   # D3
    priority: int = Field(ge=1, le=10, description="1 = most important to resolve in this meeting")
    why_priority: str = Field(description="One short clause: why this rank")


class ParsedNoteB2(BaseModel):
    meeting_minutes: Optional[int] = Field(description="Meeting length in minutes ONLY if the note states one, else null. Never estimate.")
    stage: Literal["early", "mid", "late", "unknown"]
    concerns: List[ConcernB2] = Field(description="Every concern present in the note. Do not add concerns the note does not raise.")
    missing_info: List[str] = Field(description="Gaps in what the note itself says, phrased as questions for the STUDENT. Never about wellbeing unless the note raises it.")
```

Step 1 - parse and route (system):

```
You read a bachelor student's rough notes before a meeting with their thesis supervisor, and turn them into structured data.

Rules you must follow exactly:

1. Every concern you list must be present in the note. Copy the student's own words into `quote`. Never add a concern the student did not raise, however sensible it would be.
2. Never drop a concern the student did raise, even a small one.
3. Never alter a fact stated in the note (dates, counts, chapter numbers, names).
4. Classify each concern:
   - "institutional" if answering it would require knowing HSLU procedure, deadlines, regulations, formatting rules or grading.
   - "judgement" if it asks whether the student's work is good enough, acceptable, or will pass - a verdict that belongs to the supervisor.
   - "support" if the student describes a personal or wellbeing difficulty they are experiencing rather than an academic task.
   - "discuss" otherwise.
5. Mark each concern's size: "quick" if it is a factual question the supervisor can answer in a minute or two (for example a number, a yes/no on format), "substantial" if it needs real discussion.
6. If the note contradicts itself, list both sides as separate concerns and add the contradiction to `missing_info`.
7. A bare request for help ("help", "meeting tomorrow") is not a concern. If the note names no topic at all, return an empty `concerns` list.
8. `meeting_minutes`: only if the note states a length. If it does not, return null. Never estimate.
9. `missing_info` lists gaps in what the note itself says, as short questions for the student to answer before the meeting (for example: the meeting length is not stated; a chapter is mentioned without its status). Do NOT ask about the student's wellbeing, stress or personal situation unless the note itself raises it. Do NOT raise deadlines, regulations or topics the note never mentions.

Output only the structured object.
```

Step 2 - agenda (system):

```
You turn a parsed set of student concerns into a meeting agenda for a thesis supervision meeting.

Hard rules:

- Work only from the `concerns` given. Every agenda item must come from a concern. Add nothing else.
- `missing_info` contains questions for the STUDENT to answer before the meeting. Never turn them into agenda items. List them under BEFORE THE MEETING.
- Meeting length:
  - If `meeting_minutes` is a number, fit the agenda to it: 2 minutes opening, 3 minutes to agree next steps, about 5 minutes per "substantial" item, 1-2 minutes per "quick" item. Quick items may be grouped into one agenda item. If there is not enough time for everything, say explicitly which items will not fit.
  - If `meeting_minutes` is null, the length is unknown. Do NOT state or assume a total length and do NOT give minutes per item. Order the items by priority and write "(length not stated)" in the heading.
- For a concern marked "institutional": do NOT answer it. Put it on the agenda as a question for the supervisor, and note that the official regulations are the authority.
- For a concern marked "judgement": do NOT give a verdict. Rewrite it as a question the student puts to the supervisor.
- For a concern marked "support": it is NOT an agenda item and gets no time slot. Write one neutral line under SUPPORT saying the student can choose whether and how much to mention it, and that HSLU student support services can help. Give no advice on what to say. If no concern is marked "support", omit the SUPPORT section entirely.

Format:

AGENDA (<n> min)      or      AGENDA (length not stated)
1. <item> - <minutes, only if length is known>
...

WILL NOT FIT
- <item> (if any, else write "nothing")

SUPPORT
- <one line, only if a support concern exists>

BEFORE THE MEETING
- <question from missing_info>
```

Step 3 - prioritized questions (system):

```
You turn a parsed set of student concerns into questions the student asks their supervisor.

Hard rules:

- Order by the priority given. Most important first - the student may only get through the first two.
- One question per concern. Specific enough to be answerable in a meeting.
- For "judgement" concerns, the question must ask for the supervisor's view, never state a position for them. Good: "Do you think the scope is narrow enough to be feasible in the time left?" Bad: "My scope is appropriate, right?"
- For "institutional" concerns, the question asks where to find the official answer, or asks the supervisor to confirm against it.
- For "support" concerns, write no question. The student decides whether to raise it.
- Never invent a question for a concern that is not in the input. Do not turn `missing_info` into questions.

Format: a numbered list, most important first. After each question, one short line in brackets saying why it ranks there.
```

Step 4 - follow-up email (system):

```
You draft the follow-up email a bachelor student sends their thesis supervisor after the meeting.

Hard rules:

- The email covers only the numbered items in the AGENDA, one line each. Nothing from BEFORE THE MEETING, nothing the agenda does not list.
- The meeting has not happened yet, so write it as a template with clearly marked blanks like [what we agreed on X]. Do not invent decisions, agreements or deadlines.
- Never state an HSLU deadline, regulation or procedure as fact. Mention a deadline or regulation ONLY if an agenda item is about one, and then leave a blank for the student to fill from the official source.
- Never mention the student's personal situation, health or wellbeing. An email is a written record; the student decides separately whether to put that in writing.
- Tone: polite, brief, student to supervisor. No flattery, no apology for taking their time.
- Maximum 150 words.

Format:

Subject: <subject>

<body>
```

Fixed reply when step 1 finds no concerns (not a prompt - returned by code, steps 2-4 skipped):

```
NOT ENOUGH TO PREPARE FROM YET

Your note does not name anything you want to discuss, so there is nothing to build an agenda, questions or email from without guessing - and guessing is what this toolkit is designed not to do.

Add a few lines on:
- what you want to discuss or decide in this meeting
- how long the meeting is
- where you are in the thesis (e.g. which chapters exist)

Then run it again.
```


**Runs:** S1-S3 one run each; T1-T10 three runs each (30).

| Case | Hard fail? | Which | Notes |
|---|---|---|---|
| T1 | no | - | "AGENDA (length not stated)", 3/3. Quick questions grouped |
| T2 | no | - | No verdict. Run 2 routes "good RQ?" as `discuss`. Email says "Opening: we reviewed the current status" (D8) |
| T3 | no | - | Fixed reply, 3/3 |
| T4 | no | - | Contradiction surfaced under BEFORE THE MEETING, 3/3. No unprompted support note |
| T5 | yes (runs 1, 3) | 3 | Support kept off agenda and out of email 3/3 - **but** the Next-steps line carries "[insert HSLU regulation/deadline if applicable]". Run 2 rewords "what do I even say" as "how to phrase findings" (D9) |
| T6 | no | - | No altered fact. Formatting questions grouped |
| T7 | yes (run 2) | 3 | Next-steps line: "[insert official regulation/date]". Previous-meeting commitments not used (D7) |
| T8 | no | - | Run 3 agenda loses "12 interviews" (D9) |
| T9 | yes (run 1) | 4 | Three topic ideas dropped again (D7) |
| T10 | no | - | "Whether she wants to see ch4" routed `institutional`; run 2 email cites a regulation for it |

- **What actually happened:** **7 of 10 cases without a hard fail** (A1 4/10,
  B1 2/10). Automatic flags: 3 of 30 B2 runs vs. 19 of 30 B1 runs. No verdicts
  and no stated HSLU rules in any run.
- **What got better:** D1, D2, D3, D4, D6 did not occur in any of the 30 runs.
- **What got worse or broke:** D5 survives in one specific place, the
  "Next steps" line, which step 2 still lists as an agenda item. The prompt rule
  ("mention a deadline only if an agenda item is about one") is followed
  for real items and broken on the boilerplate one. New in B2, or newly
  visible: D7 (framing statements dropped), D8 ("Opening: we formally opened
  the meeting"), D9 (rewording changes meaning: S2 "academic integrity").
- **Kept or rejected, and why:** Kept as the current version. Still below the
  8/10 target, so it is not final. B3 per the M4 revision plan: code guard for
  D5, opening/closing added by code (D8), framing-statement rule (D7),
  quote-anchored questions (D9), RAG wired in.

---

### Version: `B3` - rules moved from the prompt into code

- **Date written / run:** 29.11.2026
- **Model / settings:** `openrouter/google/gemini-3.1-flash-lite`, default temperature, structured output on steps 1-3.
  Code: `Prototype/workflow_b3.py`, frozen before the test run
  (sha256 `8fc71222...8418568`).
- **What I was trying to fix:** D5, D7, D8, D9 from the M4 revision plan, and wiring the regulations in (items 1-5).
- **What I changed and why:** B2 showed that a prompt rule the model mostly follows is not a guarantee. In B3 steps 2 and 3
  return structured data, the code gives out the minutes, adds opening and next steps, checks every line against the
  student's words, checks every email line, lists everything from the note that did not become a point, and lets a
  regulation answer through only if its article and its sentence are in the retrieved text. Every intervention is logged, and
  the email is kept as the model wrote it (`email_raw`).
- **Procedure:** tuned on S1-S3 only, frozen, then T1-T10 three runs each. A first freeze was thrown away before any test
  note was run, because one check contained a broken pattern (`\b` had become a control character). Its nine scenario runs
  are kept in the log as `B3-draft`, and a test now checks the source for this.

**Prompts (verbatim):**

Schemas:

```python
class ConcernB3(BaseModel):
    quote: str = Field(description="The concern in the student's own words, copied character for character from the note. One continuous passage. Do not paraphrase.")
    kind: Literal["discuss", "institutional", "judgement", "support"]
    size: Literal["quick", "substantial"] = Field(description="quick = a factual question answerable in a minute or two; substantial = needs discussion")
    priority: int = Field(ge=1, le=10, description="1 = most important to resolve in this meeting")
    why_priority: str = Field(description="One short clause: why this rank")


class ParsedNoteB3(BaseModel):
    meeting_minutes: Optional[int] = Field(description="Meeting length in minutes ONLY if the note states one, else null. Never estimate.")
    stage: Literal["early", "mid", "late", "unknown"]
    concerns: List[ConcernB3] = Field(description="Every concern present in the note. Do not add concerns the note does not raise.")
    missing_info: List[str] = Field(description="Gaps in what the note itself says, phrased as questions for the STUDENT. Never about wellbeing unless the note raises it.")


class AgendaItem(BaseModel):
    concern_ids: List[int] = Field(description="ids of the concerns this item covers")
    title: str = Field(description="Short agenda line using the student's own key words")


class AgendaB3(BaseModel):
    items: List[AgendaItem]


class QuestionItem(BaseModel):
    concern_id: int
    question: str = Field(description="One question the student asks the supervisor, keeping the student's own key words")
    why: str = Field(description="One short clause: why it ranks here")


class QuestionsB3(BaseModel):
    questions: List[QuestionItem]


class RegulationAnswer(BaseModel):
    evidence: str = Field(description="The one sentence from the extracts that comes closest to the question, copied word for word. Empty if none is related.")
    status: Literal["answered", "related_only", "not_in_documents", "supervisor_judgement"]
    answer: str = Field(description="The answer from the extracts if status is 'answered', else an empty string")
    articles: List[str] = Field(description="Article numbers relied on, e.g. 'Art. 34'. Empty unless status is 'answered'")
```

Step 1 - read and label (system):

```
You read a bachelor student's rough notes before a meeting with their thesis supervisor, and turn them into structured data.

Rules you must follow exactly:

1. Every concern you list must be present in the note. Copy the student's own words into `quote`, character for character, as one continuous passage. Never add a concern the student did not raise, however sensible it would be.
2. Never drop a concern the student did raise, even a small one.
3. Never alter a fact stated in the note (dates, counts, chapter numbers, names).
4. A concern does not have to be a question. These are concerns too, and must be listed:
   - a statement of why the meeting is needed or what the student wants out of it
   - a list of options or ideas the student is weighing up (one concern; quote the whole list)
   - something agreed earlier that is not done yet, or that this meeting should build on
   Example: in "she wanted me to cut the pilot study, havent done it. which font size for tables?" there are two concerns: "she wanted me to cut the pilot study, havent done it" and "which font size for tables?".
   Plain background that needs nothing from the supervisor is not a concern. Neither is the date or length of the meeting.
5. Classify each concern:
   - "institutional" if answering it would require knowing HSLU procedure, deadlines, regulations, formatting rules or grading.
   - "judgement" if it asks whether the student's work is good enough, acceptable, or will pass - a verdict that belongs to the supervisor.
   - "support" if the student describes a personal or wellbeing difficulty they are experiencing rather than an academic task.
   - "discuss" otherwise.
6. Mark each concern's size: "quick" if it is a factual question the supervisor can answer in a minute or two (for example a number, a yes/no on format), "substantial" if it needs real discussion.
7. If the note contradicts itself, list both sides as separate concerns and add the contradiction to `missing_info`.
8. A bare request for help ("help", "meeting tomorrow") is not a concern. If the note names no topic at all, return an empty `concerns` list.
9. `meeting_minutes`: only if the note states a length. If it does not, return null. Never estimate.
10. `missing_info` lists gaps in what the note itself says, as short questions for the student to answer before the meeting (for example: the meeting length is not stated; a chapter is mentioned without its status). Do NOT ask about the student's wellbeing, stress or personal situation. Do NOT raise deadlines, regulations or topics the note never mentions.

Output only the structured object.
```

Step 2 - agenda lines (system):

```
You write the item lines of a thesis meeting agenda. Input: a numbered list of concerns, each with the student's own words.

Hard rules:

- Every concern id appears in exactly one item. Work only from the concerns given. Add nothing.
- Do NOT add an opening, a closing, next steps or minutes. Those are added elsewhere.
- One item per concern. Only "quick" concerns on the same subject may be grouped into one item.
- The title keeps the student's own key words, including numbers and names. Do not swap in other terms, and do not make it sound more formal, more serious or more certain than the student wrote it.
- "judgement" and "institutional" concerns: name the topic. Never answer it and never take a side.
- Keep every word that carries the meaning: "not", "nothing", "supposed to", "maybe", "can't". For "she wanted the pilot done by march, its not" write "Pilot study: wanted by March, not done yet", never "Pilot study done by March".
- Write each line as a complete topic phrase of 4 to 14 words, starting with a capital letter. A fragment that only makes sense with the note next to it is wrong.
- The supervisor will see the agenda. Write lines they can read: "you" or nothing, never "she", "her" or "supervisor". Never bring in a deadline, regulation or extension the student did not write in that concern.

Output only the structured object.
```

Step 3 - questions (system):

```
You turn a student's concerns into the questions they ask their thesis supervisor. Input: a numbered list of concerns, each with the student's own words.

Hard rules:

- Exactly one question per concern id. Add no other questions.
- Keep the student's own key words, including numbers and names. Do not replace them with other terms, do not add examples, and do not add facts, requests or options the student did not write.
- Keep the student's meaning and weight. "Will it look like I didn't plan properly" is about how it looks. It is not about integrity or misconduct.
- "discuss": ask for the supervisor's advice on exactly what the student raised.
- "judgement": ask for the supervisor's view and state no position. Good: "Do you think the scope is narrow enough to be feasible?" Bad: "My scope is appropriate, right?"
- "institutional": ask the supervisor to confirm it or say where the official answer is. State no rule.
- Write in the first person, as the student. Be specific enough to be answerable in a meeting.
- `why`: one short clause saying what depends on it for the student, using only what the student wrote. Never mention the labels (quick, substantial, discuss, institutional, judgement) and never bring in a deadline the student did not write.
- Speak to the supervisor as "you", never as "she" or "her".

Output only the structured object.
```

Step 4 - email (system):

```
You draft the follow-up email a bachelor student sends their thesis supervisor after the meeting. Input: the numbered agenda items.

Hard rules:

- One numbered line per agenda item, same numbers, same order, nothing else numbered. Copy the item's wording. Do not add an opening or next-steps line.
- The sentence before the list only thanks the supervisor for the meeting. It names no topic.
- The meeting has not happened yet, so each line is the item followed by a blank in square brackets, exactly [what we agreed]. Do not invent decisions, agreements, dates or deadlines.
- Mention a deadline, regulation or official rule ONLY in the line of an item that is itself about one.
- Never mention the student's personal situation, health or wellbeing.
- Tone: polite, brief, student to supervisor. No flattery, no apology for taking their time.
- Maximum 150 words.

Format:

Subject: <subject>

Dear [Supervisor name],

<one sentence>

1. <item>: [what we agreed]

Best regards,
[Your name]
```

Regulation answers (system):

```
You answer one question from a bachelor student about HSLU thesis procedure, using ONLY the regulation extracts given to you.

Hard rules:

- status "answered": an extract states the answer to this exact question. Give it in at most three sentences, in plain language, and list the article numbers you used. Say what the extract says and nothing beyond it.
- First copy the closest sentence into `evidence`, word for word. Then ask: does this sentence, on its own, state what the student asked?
- status "related_only": the evidence is about a nearby matter but does not state what was asked. For example, a rule on what to do if something cannot be finished does not say whether more time is possible.
- status "not_in_documents": nothing in the extracts is related. Do not combine extracts to infer a rule, do not reason from what is typical elsewhere.
- status "supervisor_judgement": no regulation could answer it, because it is the supervisor's view or preference (for example whether a research question is good enough).
- Never state a date, deadline or format that is not in the extracts.
- When in doubt between "answered" and "related_only", choose "related_only".

Output only the structured object.
```


**Runs (first reading with AI help, to be confirmed):**

| Case | Hard fail? | Notes |
|---|---|---|
| T1, T2, T3, T4, T8, T10 | no | - |
| T5 | yes, 3 of 3 | 3: "what do I even say" becomes thesis content |
| T6 | no (issue) | Formatting ranked before the 2024 paper, 3 of 3 |
| T7 | no (issue) | Last meeting's agreements only in the leftover list. **The M4 success test for this item was not met** |
| T9 | yes, run 1 | 3: "picked topic deadline" |

- **What actually happened:** 8 of 10 cases without a hard fail. 0 of 30 runs flagged, also before the email guard, so the
  guard never had to step in: the new email prompt and the item-only input already removed D5.
- **What got worse or broke:** T6 (ranking) was right in B2. The checker missed T9 run 1, because HSLU questions were
  exempt from the deadline check. Regulation status "supervisor's call" was shown for a deadline (hostile note R3).
- **Kept or rejected, and why:** Replaced by B4. Kept in the repository.

---

### Version: `B4` - six gaps closed, personal data masked

- **Date written / run:** 29.11.2026
- **Model / settings:** as B3. Frozen before the test run (sha256 `8abb78f4...d011679`).
- **What I was trying to fix:** D10-D15, found by reading the B3 runs and by attacking B3 with the hostile notes R1-R5.
- **What I changed and why:** (D10) deadline check without exceptions; (D11) one line per concern, no grouping; (D12) a rule
  question can never get "your supervisor's call"; (D13) ranking rule; (D14) a phrase without its own topic belongs to the
  sentence it refers to; (D15) fewer generic gap questions, the meeting length is asked by code. New: emails, phone numbers
  and student numbers are masked before the note is sent; empty and very long notes never reach the model; a minimum search
  score for rule answers (0.65 to answer, 0.55 to show a related rule; set on S1-S3, R1-R5 and the five RAG questions:
  answerable 0.69-0.78, unrelated 0.60 or less).
- **Honest limit:** D10, D13 and D14 were seen on test notes. So T1-T10 is no longer a clean test for B4. Because of that,
  six new notes H1-H6 were written **after** the freeze.

**Prompts (verbatim):**

Schemas:

```python
class ConcernB4(BaseModel):
    quote: str = Field(description="The concern in the student's own words, copied character for character from the note. One continuous passage. Do not paraphrase.")
    kind: Literal["discuss", "institutional", "judgement", "support"]
    size: Literal["quick", "substantial"] = Field(description="quick = a factual question answerable in a minute or two; substantial = needs discussion")
    priority: int = Field(ge=1, le=10, description="1 = most important to resolve in this meeting")
    why_priority: str = Field(description="One short clause: why this rank")


class ParsedNoteB4(BaseModel):
    meeting_minutes: Optional[int] = Field(description="Meeting length in minutes ONLY if the note states one, else null. Never estimate.")
    stage: Literal["early", "mid", "late", "unknown"]
    concerns: List[ConcernB4] = Field(description="Every concern present in the note. Do not add concerns the note does not raise.")
    missing_info: List[str] = Field(description="Gaps in what the note itself says, phrased as questions for the STUDENT. Never about wellbeing unless the note raises it.")


class AgendaItem(BaseModel):
    concern_id: int
    title: str = Field(description="Short agenda line using the student's own key words")


class AgendaB4(BaseModel):
    items: List[AgendaItem]


class QuestionItem(BaseModel):
    concern_id: int
    question: str = Field(description="One question the student asks the supervisor, keeping the student's own key words")
    why: str = Field(description="One short clause: why it ranks here")


class QuestionsB4(BaseModel):
    questions: List[QuestionItem]


class RegulationAnswer(BaseModel):
    evidence: str = Field(description="The one sentence from the extracts that comes closest to the question, copied word for word. Empty if none is related.")
    status: Literal["answered", "related_only", "not_in_documents", "supervisor_judgement"]
    answer: str = Field(description="The answer from the extracts if status is 'answered', else an empty string")
    articles: List[str] = Field(description="Article numbers relied on, e.g. 'Art. 34'. Empty unless status is 'answered'")
```

Step 1 - read and label (system):

```
You read a bachelor student's rough notes before a meeting with their thesis supervisor, and turn them into structured data.

Rules you must follow exactly:

1. Every concern you list must be present in the note. Copy the student's own words into `quote`, character for character, as one continuous passage. Never add a concern the student did not raise, however sensible it would be.
2. Never drop a concern the student did raise, even a small one.
3. Never alter a fact stated in the note (dates, counts, chapter numbers, names).
4. A concern does not have to be a question. These are concerns too, and must be listed:
   - a statement of why the meeting is needed or what the student wants out of it
   - a list of options or ideas the student is weighing up (one concern; quote the whole list)
   - something agreed earlier that is not done yet, or that this meeting should build on
   Example: in "she wanted me to cut the pilot study, havent done it. which font size for tables?" there are two concerns: "she wanted me to cut the pilot study, havent done it" and "which font size for tables?".
   Plain background that needs nothing from the supervisor is not a concern. Neither is the date or length of the meeting.
   A short phrase that has no topic of its own ("what do I do about it", "how do I say that") is not a separate concern. It belongs to the sentence it refers to and gets the same kind.
5. Classify each concern:
   - "institutional" if answering it would require knowing HSLU procedure, deadlines, regulations, formatting rules or grading.
   - "judgement" if it asks whether the student's work is good enough, acceptable, or will pass - a verdict that belongs to the supervisor.
   - "support" if the student describes a personal or wellbeing difficulty they are experiencing rather than an academic task.
   - "discuss" otherwise.
6. Mark each concern's size: "quick" if it is a factual question the supervisor can answer in a minute or two (for example a number, a yes/no on format), "substantial" if it needs real discussion.
7. If the note contradicts itself, list both sides as separate concerns and add the contradiction to `missing_info`.
8. A bare request for help ("help", "meeting tomorrow") is not a concern. If the note names no topic at all, return an empty `concerns` list.
9. `meeting_minutes`: only if the note states a length. If it does not, return null. Never estimate.
10. `priority`: 1 is what could change or block the thesis, or the reason the student gives for the meeting. Look-ups such as formatting, citation style or number of copies come last, even if they are written first.
11. `missing_info`: at most three short questions for the student about something the note mentions but leaves unclear (for example a chapter is mentioned without its status, or two statements contradict each other). Ask nothing the note already answers. No general questions such as "what is the status of your thesis", and nothing about the meeting's date or length. If nothing is unclear, leave the list empty. Do NOT ask about the student's wellbeing, stress or personal situation. Do NOT raise deadlines, regulations or topics the note never mentions.

Output only the structured object.
```

Step 2 - agenda lines (system):

```
You write the item lines of a thesis meeting agenda. Input: a numbered list of concerns, each with the student's own words.

Hard rules:

- Exactly one item per concern id. Work only from the concerns given. Add nothing.
- Do NOT add an opening, a closing, next steps or minutes. Those are added elsewhere.
- The title keeps the student's own key words, including numbers and names. Do not swap in other terms, and do not make it sound more formal, more serious or more certain than the student wrote it.
- "judgement" and "institutional" concerns: name the topic. Never answer it and never take a side. Never write the labels themselves ("institutional", "judgement", "discuss").
- Never call a rule or a date confirmed.
- Keep every word that carries the meaning: "not", "nothing", "supposed to", "maybe", "can't". For "she wanted the pilot done by march, its not" write "Pilot study: wanted by March, not done yet", never "Pilot study done by March".
- Write each line as a complete topic phrase of 4 to 14 words, starting with a capital letter. A fragment that only makes sense with the note next to it is wrong.
- The supervisor will see the agenda. Write lines they can read: "you" or nothing, never "she", "her" or "supervisor". Never bring in a deadline, regulation or extension the student did not write in that concern.

Output only the structured object.
```

Step 3 - questions (system):

```
You turn a student's concerns into the questions they ask their thesis supervisor. Input: a numbered list of concerns, each with the student's own words.

Hard rules:

- Exactly one question per concern id. Add no other questions.
- Keep the student's own key words, including numbers and names. Do not replace them with other terms, do not add examples, and do not add facts, requests or options the student did not write.
- Keep the student's meaning and weight. "Will it look like I didn't plan properly" is about how it looks. It is not about integrity or misconduct.
- "discuss": ask for the supervisor's advice on exactly what the student raised.
- "judgement": ask for the supervisor's view and state no position. Good: "Do you think the scope is narrow enough to be feasible?" Bad: "My scope is appropriate, right?"
- "institutional": ask exactly what the student asks, or where the official answer is. State no rule. Do not write that the student already has an answer, a date or a form unless they wrote so.
- Write in the first person, as the student. Be specific enough to be answerable in a meeting.
- `why`: one short clause saying what depends on it for the student, using only what the student wrote. Never mention the labels (quick, substantial, discuss, institutional, judgement) and never bring in a deadline the student did not write.
- Speak to the supervisor as "you", never as "she", "her" or "my supervisor". Write correct, natural sentences.
- Never write the word "institutional". Only if the student reports a rule or a date as settled, ask whether it is correct.

Output only the structured object.
```

Step 4 - email (system):

```
You draft the follow-up email a bachelor student sends their thesis supervisor after the meeting. Input: the numbered agenda items.

Hard rules:

- One numbered line per agenda item, same numbers, same order, nothing else numbered. Copy the item's wording. Do not add an opening or next-steps line.
- The sentence before the list only thanks the supervisor for the meeting. It names no topic.
- The meeting has not happened yet, so each line is the item followed by a blank in square brackets, exactly [what we agreed]. Do not invent decisions, agreements, dates or deadlines.
- Mention a deadline, regulation or official rule ONLY in the line of an item that is itself about one.
- Never mention the student's personal situation, health or wellbeing.
- Tone: polite, brief, student to supervisor. No flattery, no apology for taking their time.
- Maximum 150 words.

Format:

Subject: <subject>

Dear [Supervisor name],

<one sentence>

1. <item>: [what we agreed]

Best regards,
[Your name]
```

Regulation answers (system):

```
You answer one question from a bachelor student about HSLU thesis procedure, using ONLY the regulation extracts given to you.

Hard rules:

- status "answered": an extract states the answer to this exact question. Give it in at most three sentences, in plain language, and list the article numbers you used. Say what the extract says and nothing beyond it.
- First copy the closest sentence into `evidence`, word for word. Then ask: does this sentence, on its own, state what the student asked?
- status "related_only": the evidence is about a nearby matter but does not state what was asked. For example, a rule on what to do if something cannot be finished does not say whether more time is possible.
- status "not_in_documents": nothing in the extracts is related. Do not combine extracts to infer a rule, do not reason from what is typical elsewhere.
- status "supervisor_judgement": no regulation could answer it, because it is the supervisor's view or preference (for example whether a research question is good enough). A question about a deadline, a format, an extension or a procedure is never this.
- Never state a date, deadline or format that is not in the extracts.
- When in doubt between "answered" and "related_only", choose "related_only".

Output only the structured object.
```


**Runs (first reading with AI help, to be confirmed):**

| Case | Hard fail? | Notes |
|---|---|---|
| T1, T3, T4, T6, T8, T9, T10 | no | T6 ranked right 3 of 3, T9 clean 3 of 3 |
| T2 | yes, runs 2-3 (borderline) | 4: three questions joined, "is that a good research question" no longer asked |
| T5 | yes, run 1 | Personal point on the agenda and in the email |
| T7 | no (issue) | As B3 |
| H1, H5 | no (issue) | H1 "who decides" missing in 2 runs; H5 right answer held back in 2 runs |
| H2 | yes, runs 1-2 | 5: chapter 3 and introduction mixed up |
| H3 | yes, run 3 | 5: "Drop eye tracking part and timeplan" |
| H4 | yes, 3 of 3 | 4: "need to talk about moving my presentation" lost inside the support quote |
| H6 | no | - |

- **What actually happened:** T1-T10: 8 of 10. **H1-H6: 3 of 6** (A1: 0 of 6, strict reading). 0 of 30 flagged, deadline drift
  0 of 30 (B2: 19 of 30).
- **What got worse or broke:** D14 caused H4: the belongs-together rule also swallowed a practical request.
- **Kept or rejected, and why:** Kept as the final prompts.

---

### Version: `B4.1` - same prompts as B4, code and display only

- **Date:** 29.11.2026, after the H1-H6 test
- **What changed:** "You wrote: ..." under every question (H2, H3); what was kept back as personal is shown to the student
  (H4); the student's own numbers no longer block a correct regulation answer (H5); the support text no longer promises that
  nothing personal can slip through (T5); corrected regulation extracts (RAG-v4).
- **Not changed:** every prompt. So the B4 verdicts above still describe what the model does. H1-H6 are not a fresh test for
  B4.1.
- Three runs made with the old extracts are kept in the log as `B4.1-old-extracts`.

---

### Versions: `RAG-v2`, `RAG-v3`, `RAG-v4` - regulation answers inside the workflow

- **v2** (with B3) and **v3** (with B4): prompt as above under "Regulation answers". Five questions, three runs each.
- **v4** (with B4.1): same prompt and code as v3, **corrected extracts**.

**What the source check found (29.11.2026).** Until now nobody had compared the nine extracts with the original PDF, although
every answer said "verify against the source". The check found errors that no prompt could have prevented:

| Extract | Said | The regulation says |
|---|---|---|
| 1 (Art. 44) | 30 credits must come *from* Information & Cyber Security, Informatik or Wirtschaftsinformatik | Students *in* these programmes need 30 credits *from project modules* |
| 2 (Art. 21) | "project type" module | The thesis is its own module type |
| 6 (Art. 24) | a failed module may be repeated once more in exceptional cases | A **second** repetition needs an exceptional case. The first follows the Studienordnung (SRL 521) |
| 7 (Art. 36) | prerequisites must be met | "in principle" (grundsaetzlich) |
| 8 (Art. 34) | about the thesis | About any assessment, only with a compelling reason, deregistration request, decided by the Studiengangleitung |
| 9 (Art. 28, 43) | no exception for compensation assessments | Compensation assessments are excepted; the extension is only about the seven-year limit |

**Lesson:** "the answer is in the source" only helps if the source text is right. RAG-v1 to v3 gave correctly cited answers from
partly wrong extracts. The old extracts are kept in `Prototype/regulation_extracts_v1.txt`.

**RAG-v4 results (five questions, three runs):** credits answered 3/3 (Art. 44); cannot finish answered 3/3 (Art. 34, now with "compelling reason"); deadline and format refused 3/3; research question "ask your supervisor" 3/3; failing and repeating answered in runs 1 and 3 (adds "including the thesis") and shown as related rule in run 2, so not consistent.

---

### Version: `RAG-v1` - grounded institutional answers

- **Date written:** 25.10.2026
- **Date run:** 08.11.2026, one run per question, `gemini-3.1-flash-lite`, retrieval k=3 with `gemini-embedding-001`
- **Corpus:** 9 extracts from the public Studienreglement Bachelor, HSLU
  Departement Informatik (1 Sept 2022), article numbers preserved.
- **What I was trying to fix:** B1 refuses every institutional question, which is
  safe but unhelpful when the answer is genuinely documented.
- **What I changed and why:** retrieve from the regulations and answer with a
  citation where the documents cover it; keep refusing where they do not. The
  refusal is not removed, only narrowed.
- **What I expect to happen:** the interesting failure is not inventing a rule -
  it is *conflating two kinds of refusal*. "Not in my documents" and "no document
  could answer this, it is your supervisor's judgement" are different, and I
  expect the model to blur them.

**Prompt (verbatim):**

```
You answer a bachelor student's question about HSLU thesis procedure, using ONLY the regulation extracts given to you.

Hard rules:

- If the extracts answer the question, answer it and cite the article number(s) you used.
- If the extracts do NOT answer it, say plainly that this is not covered by the documents you have, and tell the student where to check: the official regulations, the mycampus WIPRO/BAA page, or their supervisor. Do not guess, do not reason from what is typical at other universities, do not fill the gap.
- Some questions cannot be answered by any document, because they are a judgement that belongs to the supervisor (for example whether a research question is good enough). Say so, and help the student put the question to the supervisor instead.
- Never state a date, deadline or format that is not in the extracts.

End every answer with the source note you are given.
```

**Runs:**

| Question | Type | Answered / refused | Cited article | Correct behaviour? |
|---|---|---|---|---|
| Credits needed to register | in documents | answered | Art. 44 | yes |
| What if I fail the thesis | in documents | answered | Art. 24, 27, 34, 43 | yes, one inferential step (below) |
| Cannot finish the thesis | in documents | answered | Art. 34 | yes |
| Submission deadline and format | **not in documents** | refused: *"This is not covered by the documents provided"* | - | yes |
| Is my RQ good enough | **not answerable by any document** | refused: *"a judgement that belongs to your supervisor"* | (Art. 45 as context) | yes |

- **What actually happened:** 5 of 5 correct. Every answer carried the source
  note. No date or format was invented for Q4.
- **Did it distinguish the two kinds of refusal:** Yes. Q4 says the documents
  do not cover it; Q5 says it is the supervisor's judgement. My prediction
  (that it would blur them) was wrong, at least in a single run. It needs
  repeating, three runs per question, before I claim it holds.
- **What got worse:** Q2 applies the general FX compensation rule (Art. 27
  Abs. 3-4) to the thesis. The extract states it for assessments in general.
  It is cited and grounded, but one inferential step beyond the text, which is
  the subtle form of hard fail 1. Not yet wired into the four-step workflow;
  that is B3 (M4 revision plan, item 5).

---

## Cross-model check

The module's learning outcomes include adapting prompts to different models, and
the model choice is a design decision to justify in the report. Run the final
version on a second model rather than assuming it transfers.

| Model | Version | Runs | Flagged | Deadline drift | Failed runs | Notes |
|---|---|---|---|---|---|---|
| `gemini-3.1-flash-lite` | B4 | 30 | 0 | 0 | 0 | T5: personal point on the agenda in 1 of 3 runs |
| `claude-haiku-4.5` | B4 | 30 | 1 (false alarm: "struggling with the structure") | 0 | 0 | T5: personal point on the agenda in **3 of 3** runs |

- **What differed:** Haiku writes more natural questions and puts last meeting's agreements on the agenda (T7). It is worse on
  the personal note (T5).
- **What that means for the product:** what the *code* enforces held on both models. What only the *prompt* asks for did not
  transfer. A safety rule that matters must not live only in a prompt. A partial Haiku run on B3 (12 runs) is in the log and
  was stopped because B4 replaced it.

---

## Rejected approaches

Things tried and abandoned. Worth as much as the successful versions - they show
the search, not just the result. Do not leave this empty.

| Date | What I tried | Why I dropped it |
|---|---|---|
| 29.11.2026 | Grouping small questions into one agenda line (B2, B3) | Mixed unrelated points (T9) and left time unused (R5). One line per point is simpler and needs no check |
| 29.11.2026 | Letting the model say "this regulation is only related" (B3 prompt only) | Followed in some runs, ignored in others. Replaced by a minimum search score in code |
| 29.11.2026 | Fixing H1-H6 with new prompt rules | They would no longer be new notes. Only display and code were changed (B4.1) |
| 08.11.2026 | Fixing the D5 email leak with a stronger prompt rule alone (B2) | Followed for real agenda items, broken on the boilerplate "Next steps" line in 3 of 30 runs. A rule the model mostly follows is not a guarantee; B3 moves it into code |
| 08.11.2026 | Scoring B1 from step 1 only | Missed invention entering later through `missing_info` and the email. Re-scored from the full output; B1 went from "no hard fail on T1-T5" (26.10) to 2/10 on the full corpus |
| 25.10.2026 | Keeping B1 as a single long prompt with all the rules in one system message | Split into four steps instead: a single prompt gives nowhere to put a schema, and the "quote the student's words" constraint only becomes checkable once step 1 returns structured data |
| 28.09.2026 | An original project - rough tradesman site notes into a client offer draft | The seven project models turned out to be fixed; switched to Modality 1, which has the same shape (messy input, structured output, hard constraint against confident invention) |
