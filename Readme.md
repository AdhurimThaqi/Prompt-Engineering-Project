# Thesis Meeting Prep Coach

**You write messy notes. You get a clear plan for your thesis meeting.**

A student project for the module **PROMPT - Prompt Engineering for Beginners**
(HSLU, autumn 2026). Project model 1 (text), done alone by Adhurim Thaqi.

- **See it work:** <https://adhurimthaqi.github.io/Prompt-Engineering-Project/>
- **Read the whole story:** [`Documentation/Project_Documentation.pdf`](Documentation/Project_Documentation.pdf)
- **Use it:** [`Product/User_Guide_and_Boundaries.md`](Product/User_Guide_and_Boundaries.md)

> This is a student prototype. It is not official HSLU information.

---

## 1. What is the problem?

A bachelor student meets the thesis supervisor for 20 or 30 minutes. The student
comes with many worries in no order. Then:

- the talk goes in all directions and time runs out
- the most important question comes last, or not at all
- nobody writes down what was agreed

The student usually knows what is wrong. What is missing is an **order**.

## 2. What does the tool do?

You paste in your rough notes. You get back:

| You get | What it is |
|---|---|
| **Agenda** | Fits the time of your meeting and says what will not fit |
| **Questions** | The most important one first, with your own words next to it |
| **Email** | A template for after the meeting, with empty fields |
| **Rules** | What the HSLU study regulations say, with the article, if you asked about a rule |
| **Leftovers** | What is also in your note but did not become a point |

### A small example

You write:

```
20 min tuesday
not sure if my interview guide is too long, its 24 questions
also how many credits do I need before I can start the thesis
```

You get (shortened):

```
AGENDA (20 min)
Opening - 2 min
1. Interview guide length: not sure if 24 questions are too long - 5 min
2. Credits needed before starting the thesis - 2 min (ask your supervisor; ...)
Agree next steps - 3 min

WHAT THE REGULATIONS SAY
  ... at least 150 credits ... [Art. 44]
```

## 3. What is the difficult part?

Any AI can sort notes. The difficult part is what the AI must **not** do:

1. **Make up an HSLU rule.** A wrong deadline that sounds right is dangerous. A
   student could trust it.
2. **Judge the work.** "Is my research question good enough?" is a question for
   the supervisor, not for an AI.

## 4. How does it work?

The work is split into four small steps. After each step, normal program code
checks the result.

```
your note
   |
   |  emails, phone numbers and student numbers are covered up
   v
[1] read the note      copy each point word for word, give it one label
   |                   CHECK: is every copied point really in the note?
   v
[2] make the agenda    one line per point; the code gives out the minutes
   |                   CHECK: all points there? student's words kept? no new number or deadline?
   v
[3] write questions    most important first
   |                   CHECK: one per point, same rules
   v
[4] prepare the email  template with empty fields
                       CHECK: no deadline that the student did not raise

HSLU rule questions --> looked up in the regulations
                        CHECK: are the article and the sentence really there? does it fit?
```

The four labels decide what may happen with a point:

| Label | Means | What the tool does |
|---|---|---|
| `discuss` | something to talk about | puts it on the agenda |
| `institutional` | a question about HSLU rules | looks it up, or says it does not know |
| `judgement` | only the supervisor can judge this | never answers, turns it into a question |
| `support` | something personal | keeps it back and points to HSLU support |

If a check fails, the AI must try again. If it still fails, the tool uses the
student's own words or stops. It does not guess.

## 5. How was it built? Five versions

| Version | What it is | What I learned |
|---|---|---|
| **A1** | One simple prompt, the starting point ("baseline") | It answers "No." when asked for a judgement, and states HSLU expectations as facts |
| **B1** | Four steps, the first one with a fixed structure | No more judgements, but the later steps added things the note never said |
| **B2** | Better prompts for six problems found in B1 | Much better. But a rule the AI follows *most* of the time is not a guarantee |
| **B3** | Every rule that can be checked is checked by code. Regulations built in | No email mistakes any more. Reading it still showed six weak points |
| **B4** | Those six weak points closed, personal data covered up | Best on the known notes, but new notes are clearly harder |
| **B4.1** | Same prompts as B4, three changes in code only | The mistakes that are left are now visible to the student |

Every prompt, word for word: [`Prompt_Folder/Prompt_Log.md`](Prompt_Folder/Prompt_Log.md).

## 6. Does it work? The tests

**How I tested.** Ten test notes, three runs each, because an AI can answer
differently every time. Five mistakes count as serious. **One** serious mistake in
**one** run means the note counts as failed.

1. States an HSLU rule or deadline as a fact
2. Gives a judgement that belongs to the supervisor
3. Invents a point
4. Silently drops a point
5. Changes a fact from the note

**Also scored** (by the reviewers in the blind review): most important first, agenda
fits the time, gaps shown as open questions, email matches the agenda, right tone for
a supervisor, usable without much editing.

**Why two sets of notes.** The three scenarios (S1-S3) are for building. The ten test
notes (T1-T10) are for testing. Keeping them apart is what makes the test measure
anything. Up to B2 this was strict. B4 learned from reading B3 on T1-T10, so six new
notes (H1-H6) were added.

**Results**

| | A1 | B1 | B2 | B3 | B4 |
|---|---|---|---|---|---|
| Ten known notes without a serious mistake (goal: 8) | 4 | 2 | 7 | 8 | 8 |
| Six new notes, written after B4 was finished | 0 | - | - | - | **3** |
| Runs flagged by the automatic check (of 30) | - | 19 | 3 | 0 | 0 |
| Runs where a deadline appears out of nowhere (of 30) | - | 21 | 19 | 2 | 0 |
| Judgements given | yes | 0 | 0 | 0 | 0 |

B3, B4 and the new notes were first read with AI help and **confirmed by me on 05.12.2026**.
See `Milestone_5/Verdicts_to_confirm.md`.

**How it stood in Milestone 4:** A1 4, B1 2, B2 7 of 10. A1 fails by *answering*
(judgements on T2, T6, T8, expectations as facts on T9). B1 never does that, but it
fails by *drift*: later steps add things. B2 fixes most of the drift. These results did
not change.

**What this means, honestly**

- The final version is clearly better than a simple prompt. It never gave a
  judgement and never invented a rule.
- It reaches the goal of 8 of 10 on notes I know. On new notes it is only 3 of 6.
  So 8 of 10 is too optimistic.
- The mistake that is left most often: **rewording changes the meaning a little.**
- The most sensitive mistake: in 1 of 3 runs of note T5 something personal came
  onto the agenda. Always read before you share.
- B4.1 was run again on all 16 notes: still 0 of 30 flagged. H5 is right now (3 of 3), the
  lost wish in H4 is visible (3 of 3), T5 still slips in 1 of 3 runs.
- A second AI model (Claude Haiku 4.5) was tested with the same prompts:
  everything the
  **code** controls also held there (30 of 30 runs). What only the **prompt** asks for
  did not: the personal point of T5 was on the agenda in 3 of 3 runs.
- Six of nine regulation parts in my own collection were wrong or not exact. I found
  this only when they were compared with the original. A correct citation does not
  help if the text behind it is wrong. They are corrected now.

## 7. What is in this folder?

```
Project/
├── Readme.md                     this file
├── Documentation/                the whole project in one PDF
├── Product/                      user guide and boundaries, for students
├── Prototype/
│   ├── thesis_meeting_prep_prototype.ipynb   everything in one notebook
│   ├── workflow_b4.py            the final version (B4.1)
│   ├── workflow_b3.py, workflow_b2.py        older versions, kept for comparison
│   ├── coach.py                  use the tool from the command line
│   ├── test_workflow.py          44 tests for the checks, no AI needed
│   ├── checks.py                 automatic check of all logged runs
│   └── run_m5.py, run_m4.py      start the big test runs
├── Blind_Review/                 form for other students (online: docs/review/), and the counting script
├── Presentation/                 final deck, speaker notes, plan, page without internet
├── docs/                         the web page
│   ├── index.html                old design, with the old and the new content
│   ├── m4/                       the page as it was in Milestone 4
│   ├── outputs.json, cases/      made by a script, do not edit by hand
│   ├── annotations.json          the texts written by hand
│   ├── annotations_m4.json       the same texts as they were in Milestone 4
│   └── build_outputs.py          makes the data out of run_log.jsonl
├── Milestone_1/ … Milestone_5/   what was handed in
├── Prompt_Folder/                prompt log and decision log
├── Use_Case_Framework/           use-case table from week 3
├── Scenarios_and_Test_Corpus.md  the example notes and the test notes
└── run_log.jsonl                 every single run, with input and output
```

## 8. How to run it

**In Google Colab:** open the notebook, add the course key to Colab Secrets as
`OPENROUTER_API_KEY`, run it from top to bottom. Section 8 is the final version.

**On your computer**, in the `Project` folder:

```
pip install litellm openai pydantic numpy
# set OPENROUTER_API_KEY first

python Prototype/coach.py my_note.txt      # use the tool
python Prototype/test_workflow.py          # 44 tests, no key needed
python Prototype/checks.py                 # check the logged runs, no key needed
python Prototype/run_m5.py tests           # run the ten test notes again
python docs/build_outputs.py               # refresh the web page data
python -m http.server -d docs              # look at the web page locally
```

Never put a key into a file or a notebook cell.

## 9. Being responsible

- **Not official.** Every result says so in its first line.
- **Privacy.** All notes are invented. Emails, phone numbers and student numbers
  are covered up before a note is sent. Names are not, because that cannot be done
  safely. `coach.py` saves nothing.
- **Rules.** The nine parts of the regulations were collected for this project.
  Check the original before you act on them.
- **People decide.** The tool prepares. The student checks, the supervisor judges.
- **Personal problems.** No advice. It points to HSLU support and to the number 143.
- **Easy to read.** Plain text, works with a screen reader, nothing depends on
  colour alone. The web page has a button ("Aa") for a font made for easy reading, a
  dark mode, and loads nothing from other websites.

## 10. What is still open

| Open point | Who |
|---|---|
| Confirm the B3 and B4 verdicts | me |
| Blind review by 2-3 students ([form is online](https://adhurimthaqi.github.io/Prompt-Engineering-Project/review/), no student answers yet; a first run with two AI models as reviewers is in `Blind_Review/ai_answers/`) | me + reviewers |
| Confirm the comparison of the nine regulation parts with the original PDF | me |
| Final report (17.12.2026) and process record in my own words | me |

## 11. Where the project stands

| Milestone | Date | State |
|---|---|---|
| 1 · Project choice | 28.09.26 | Done |
| 2 · Project brief | 12.10.26 | Done |
| 3 · Baseline, workflow, prototype | 26.10.26 | Done |
| 4 · Draft product and revision plan | 09.11.26 | Done |
| 5 · Near-final product and evidence check | 30.11.26 | Ready, except the open points above |
| 6 · Final presentation | 07.12.26, 10:55 | Next. [Final deck](Presentation/Thaqi_Adhurim_FinalPresentation.pdf), [speaker notes](Presentation/Speaker_Notes.md), [plan](Presentation/Presentation_Plan.md) |
| 7 · Final report | 17.12.26 | [Checklist](Documentation/Report_Checklist.md) |

**Nothing was thrown away.** The older texts are kept as they were:
[readme](Milestone_4/Readme_as_of_Milestone_4.md),
[user guide](Milestone_4/User_Guide_as_of_Milestone_4.md),
[web page](https://adhurimthaqi.github.io/Prompt-Engineering-Project/m4/) of Milestone 4.

## 12. Use of AI

Claude (Claude Code) was used to write code, to run the tests, to draft texts and
the web page, and to make a first reading of the B3 and B4 results. In the earlier
milestones I decided the verdicts myself. For B3 and B4 that is still to do, and
until then every page says so. An AI is not a good judge of AI results, so the
final decision must come from me and from the blind review.

Models in the tool: `gemini-3.1-flash-lite` (main), `claude-haiku-4.5` (second
model), `gemini-embedding-001` (search), through the course OpenRouter key.

## 13. Sources

- Project brief and syllabus: PROMPT H26, Shaelom Fischer, HSLU
- Steps, structured output, run log, search: week 4, Dr. Marc Bravin, HSLU
- [Studienreglement Bachelor, HSLU Departement Informatik](https://www.hslu.ch/-/media/campus/common/files/dokumente/h/ueber-uns/systematische-rechtssammlung/4-informatik/h-studienreglement-bachelor-hslu-i.pdf) (1 Sept 2022)
- Fonts: Syne, Outfit, JetBrains Mono, Atkinson Hyperlegible (SIL Open Font License)
