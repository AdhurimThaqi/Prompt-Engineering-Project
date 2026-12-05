# Thesis Meeting Prep Coach

**The whole project, from the first idea to the near-final product**

Adhurim Thaqi · PROMPT - Prompt Engineering for Beginners · HSLU, autumn 2026  
Individual project, model 1 (text) · State: 29.11.2026

*Student project, not official HSLU information. All student notes are invented.*

---

## 1 · The project in one minute

**The goal.** Help a bachelor student to prepare a meeting with the thesis
supervisor. The student writes messy notes. The tool makes a clear plan: an agenda,
the questions in the right order, and an email for afterwards.

**The difficult part.** The tool must not make up HSLU rules, and it must not judge
the student's work. A normal AI does both.

**The way.** The work is split into four small steps. After each step, normal program
code checks what the AI wrote.

**The result.** On ten known test notes, a simple prompt passes 4, the final version 8.
On six new notes, a simple prompt passes 0, the final version 3. It never made up a
rule by itself and never gave a judgement. It can still change the meaning of a sentence a
little.

<div class="fig">
<svg viewBox="0 0 720 150" role="img" aria-label="Messy note goes in, four results come out">
<rect x="4" y="20" width="206" height="110" fill="#fff8d6" stroke="#c9b458"/>
<text x="16" y="48" font-size="13">20 min tuesday</text><text x="16" y="72" font-size="13">guide too long?? 24 questions</text><text x="16" y="96" font-size="13">how many credits do I need</text>
<path d="M214 75 H284" stroke="#1f3fbf" stroke-width="3" fill="none"/><path d="M284 66 l16 9 -16 9z" fill="#1f3fbf"/>
<g font-size="14"><rect x="312" y="6" width="190" height="62" fill="#eef2f8" stroke="#cdd6e4"/><text x="326" y="42">Agenda that fits the time</text>
<rect x="518" y="6" width="190" height="62" fill="#eef2f8" stroke="#cdd6e4"/><text x="532" y="42">Questions, sorted</text>
<rect x="312" y="80" width="190" height="62" fill="#eef2f8" stroke="#cdd6e4"/><text x="326" y="116">Email with empty fields</text>
<rect x="518" y="80" width="190" height="62" fill="#eef2f8" stroke="#cdd6e4"/><text x="532" y="116">Rules, with the article</text></g>
</svg></div>

---

## 2 · The problem and the user

A student has 20 or 30 minutes with the supervisor and comes with a list of worries in
no order. The talk goes in all directions, the most important question comes last, and
nobody writes down what was agreed.

| | |
|---|---|
| **Who uses it** | A bachelor student before a thesis meeting |
| **What goes in** | Rough notes, as the student would write them |
| **What comes out** | Agenda, sorted questions, email template, rule answers, leftovers |
| **What it does not do** | Write the thesis, judge it, or replace the supervisor |

**Two dangers**

1. **Invented rules.** Asked about a deadline, an AI can write something that sounds
   official. A student could trust it and miss the real one.
2. **Replaced judgement.** Asked "is my research question good enough?", an AI gives a
   verdict. That belongs to the supervisor.

---

## 3 · How the tool works

<div class="fig">
<svg viewBox="0 0 720 250" role="img" aria-label="Four steps with a code check after each step">
<g font-size="13.5" text-anchor="middle">
<rect x="6" y="20" width="160" height="92" fill="#dfe8ff" stroke="#1f3fbf"/><text x="86" y="46" font-weight="700">1 Read the note</text><text x="86" y="70">copy every point</text><text x="86" y="90">word for word, label it</text>
<rect x="188" y="20" width="160" height="92" fill="#dfe8ff" stroke="#1f3fbf"/><text x="268" y="46" font-weight="700">2 Agenda</text><text x="268" y="70">one line per point,</text><text x="268" y="90">code gives the minutes</text>
<rect x="370" y="20" width="160" height="92" fill="#dfe8ff" stroke="#1f3fbf"/><text x="450" y="46" font-weight="700">3 Questions</text><text x="450" y="70">most important</text><text x="450" y="90">first</text>
<rect x="552" y="20" width="160" height="92" fill="#dfe8ff" stroke="#1f3fbf"/><text x="632" y="46" font-weight="700">4 Email</text><text x="632" y="70">template with</text><text x="632" y="90">empty fields</text>
<g stroke="#46536e" stroke-width="2"><path d="M86 112v26M268 112v26M450 112v26M632 112v26M166 66h22M348 66h22M530 66h22"/></g>
<g fill="#fff" stroke="#126b3f"><rect x="6" y="138" width="160" height="76"/><rect x="188" y="138" width="160" height="76"/><rect x="370" y="138" width="160" height="76"/><rect x="552" y="138" width="160" height="76"/></g>
<g fill="#126b3f"><text x="86" y="162" font-weight="700">Code check</text><text x="86" y="184">is it really</text><text x="86" y="202">in the note?</text>
<text x="268" y="162" font-weight="700">Code check</text><text x="268" y="184">all points? own words?</text><text x="268" y="202">no new number?</text>
<text x="450" y="162" font-weight="700">Code check</text><text x="450" y="184">one per point?</text><text x="450" y="202">speaks to "you"?</text>
<text x="632" y="162" font-weight="700">Code check</text><text x="632" y="184">no deadline nobody</text><text x="632" y="202">asked about?</text></g>
<text x="360" y="242" fill="#46536e">If a check fails: try again. If it still fails: use the student's own words, or stop. Never guess.</text>
</g></svg></div>

**Before step 1**, emails, phone numbers and student numbers are covered up.

**Every point gets one label.** The label decides what may happen:

| Label | Means | What the tool does |
|---|---|---|
| `discuss` | something to talk about | agenda |
| `institutional` | a question about HSLU rules | looks it up, or says it does not know |
| `judgement` | only the supervisor can judge | never answers, makes it a question |
| `support` | something personal | keeps it back, points to HSLU support and to 143 |

**Rules.** The tool knows nine short parts of the official study regulations. It searches
them first. An answer is shown only if four things are true: the sentence is really in
the text, the article is really there, no number comes from nowhere, and the text fits
the question well enough. Otherwise it says "not covered". If no rule can answer the
question at all, it says "ask your supervisor". Those are two different answers, on
purpose.

**Leftovers.** Everything in the note that did not become a point is listed, so nothing
disappears without the student seeing it.

---

## 4 · The journey

### Milestone 1 (28.09.) - choosing the project

The first idea was a different one: turning a tradesman's site notes into an offer. The
seven project models turned out to be fixed, so I changed to model 1. The shape is the
same: messy notes in, a clear result out, and nothing invented. I asked one classmate to
work as a pair, got no answer in time, and continued alone.

**Decided here:** invented notes only (real ones would describe real supervisors), three
runs per test (one run measures luck), and a clear list of serious mistakes.

### Milestone 2 (12.10.) - the plan

User, need, limits and the test method were written down before any building. Two sets of
notes were kept apart: **three scenarios** to build with, **ten test notes** to test with.

**The five serious mistakes:** states an HSLU rule as a fact · judges the work · invents a
point · silently drops a point · changes a fact. One of them, once, fails the note.

### Milestone 3 (26.10.) - first versions

**A1** is one plain prompt: *"Help me prepare for my thesis supervisor meeting. Here are my
notes."* I wrote down what I expected to go wrong before running it.

**B1** splits the work into four steps. The first step must copy the student's own words
for every point, so an invented point can be found by a program.

A search in the study regulations was added, with a question the documents cannot answer
on purpose.

### Milestone 4 (09.11.) - the first surprise

90 test runs. **B1 was worse than the simple prompt** (2 of 10 against 4 of 10). It never
judged, but the later steps added things that step 1 had left out. The most common one:
a deadline in the email that nobody had asked about, in 19 of 30 runs.

> A safe structure helps only as far as the structure reaches.

**B2** fixed six problems (D1-D6) and reached 7 of 10. Some of my predictions were wrong,
for example: the simple prompt did not invent a *date*, but it did invent what is
*expected*.

### Milestone 5 (29.11.) - checks in code, and the second surprise

**B3.** A rule the AI follows most of the time is not a guarantee. So every rule that can be
checked is now checked by code. Result: 8 of 10, and 0 of 30 runs flagged. But reading the
results found problems the automatic check had missed. One check had even been switched
off by a typing error. It was found before the test, and a test now looks for this.

**B4.** Six gaps closed (D10-D15), personal data covered up.

**New notes.** By then I knew the ten test notes too well. Six new notes were written after
B4 was finished. Result: **3 of 6**, not 8 of 10. The simple prompt: 0 of 6.

**Second model.** On Claude Haiku everything the code controls held in 30 of 30 runs. What
only the prompt asks for did not.

**Source check.** The nine parts of the regulations were compared with the original for the
first time. **Six were wrong or not exact.** The tool had given answers with the right
article and the wrong content.

**B4.1.** The prompts stay the same. Three changes in code make the remaining mistakes
visible, and the regulation parts are corrected.

---

## 5 · All versions at a glance

| Version | Idea | Good | Not good |
|---|---|---|---|
| A1 | one simple prompt | friendly, full of ideas | judges, states rules, adds points |
| B1 | four steps, labels, quotes | no judgement, no rules | adds deadlines and topics later |
| B2 | better prompts, steps see less | most problems gone | leak in the email, drops reasons for the meeting |
| B3 | checks in code, rules built in | 0 of 30 flagged | ranking wrong, one deadline, personal sentence |
| B4 | gaps closed, data covered up | ranking right, no deadline drift | meaning shifts on new notes |
| B4.1 | same prompts, mistakes visible | student sees own words next to each question | still needs careful reading |

---

## 6 · How it was tested

| Test | How much | What it shows |
|---|---|---|
| Ten known notes | 10 notes × 3 runs × 5 versions = 150 runs | main comparison |
| Six new notes | 6 × 3 runs, A1, B4 (B4.1 again after the changes) | does it work on notes nobody tuned for |
| Five hostile notes | 5 × 3 runs, B3 and B4 | does it break when attacked |
| Regulation questions | 5 × 3 runs per version | answer, related rule, or refusal |
| Second model | 10 notes × 3 runs | what depends on the model |
| Automatic check | all runs | points to possible mistakes |
| 44 offline tests | no AI | do the code checks do what they should |
| Notebook | 28 code cells, top to bottom | everything runs |
| Blind review | **prepared, not done yet** | what other students think |

### Results

<div class="fig">
<svg viewBox="0 0 720 236" role="img" aria-label="Notes without a serious mistake: A1 4 of 10, B1 2, B2 7, B3 8, B4 8. New notes: A1 0 of 6, B4 3 of 6">
<g font-size="14"><text x="0" y="16" font-weight="700">Ten known notes without a serious mistake (goal 8)</text>
<text x="0" y="44">A1</text><rect x="40" y="31" width="176" height="17" fill="#8a97ad"/><text x="224" y="45">4</text>
<text x="0" y="70">B1</text><rect x="40" y="57" width="88" height="17" fill="#8a97ad"/><text x="136" y="71">2</text>
<text x="0" y="96">B2</text><rect x="40" y="83" width="308" height="17" fill="#5573d8"/><text x="356" y="97">7</text>
<text x="0" y="122">B3</text><rect x="40" y="109" width="352" height="17" fill="#1f3fbf"/><text x="400" y="123">8 *</text>
<text x="0" y="148">B4</text><rect x="40" y="135" width="352" height="17" fill="#1f3fbf"/><text x="400" y="149">8 *</text>
<path d="M392 26v132" stroke="#a3221a" stroke-dasharray="4 3"/>
<text x="0" y="186" font-weight="700">Six new notes</text>
<text x="0" y="210">A1</text><text x="44" y="210">0 *</text><text x="0" y="232">B4</text><rect x="40" y="219" width="132" height="17" fill="#1f3fbf"/><text x="180" y="233">3 *</text></g></svg></div>

| | A1 | B1 | B2 | B3 | B4 |
|---|---|---|---|---|---|
| Runs flagged by the automatic check (of 30) | - | 19 | 3 | 0 | 0 |
| A deadline appears out of nowhere (of 30) | - | 21 | 19 | 2 | 0 |

\* First reading made with AI help, strict rule. Confirmed by me on 05.12.2026; the numbers did not change.

### One comparison: the same note, two tools

Note T9: *"first meeting with supervisor ... I have three topic ideas ... do I need to have
picked one already"*

| Simple prompt (A1) | Final version (B4) |
|---|---|
| *"you do **not** need to have picked one topic yet"* - a rule stated as a fact, 3 of 3 runs | *"Do I need to have picked one topic already?"* - a question for the supervisor, 3 of 3 runs |
| Nothing about where to check | "Not covered by the regulation extracts this toolkit has. Check the official regulations ... or ask your supervisor." |

---

## 7 · Failures I keep, because they taught me something

| What went wrong | What I learned |
|---|---|
| B1 was worse than the simple prompt | Read the whole output, not only the first step |
| B2 email leak | "Mostly" is not a guarantee. Put rules into code |
| B3: "picked topic deadline", not found by the check | An exception in a check is a hole in a check |
| B3 draft: a typing error switched a check off | Checks need tests too |
| B4, T5 run 1: something personal on the agenda | Do not promise what you cannot guarantee |
| B4, H4: the wish to move the presentation got lost | A rule that helps one note can hurt another |
| B4, H5: a right answer held back | A check can be too strict |
| 8 of 10, then 3 of 6 | Test on notes you have never seen |
| Six wrong regulation parts | A right citation does not help if the text is wrong |

---

## 8 · Being responsible

| Topic | What I do |
|---|---|
| **Accuracy** | Rules only with proof, otherwise "not covered". Sources compared with the original |
| **Privacy** | Invented notes only. Emails, phone and student numbers covered up. The tool saves nothing. Names are not covered up, the guide says so |
| **Not official** | First line of every result |
| **People decide** | The student checks, the supervisor judges. "You wrote" makes checking easy |
| **Personal problems** | No advice, no script. HSLU support and 143 |
| **Fairness** | Works with typos and half sentences. Written for English; German only partly |
| **Easy to use for all** | Plain text, screen reader, no meaning by colour alone, keyboard, dark mode, button for an easy-to-read font |
| **Copyright** | Regulations summarised and cited, font with an open licence |
| **Keys** | Never in a file, a cell or the log |
| **Honest use of AI** | Section 10 |

---

## 9 · Limits and what is still open

**Limits**

- New notes are harder than known ones (3 of 6).
- Rewording can still shift the meaning.
- Something personal can slip through (1 of 3 runs of T5; 3 of 3 on the second model).
- The tool knows nine short parts of the regulations, no dates and no formats.
- One person, two models, English notes. No real student has used it yet.
- The new notes were written with AI help too.

**Open**

| What | When |
|---|---|
| Confirm the B3/B4 verdicts and the regulation parts myself | now |
| Blind review with 2-3 students ([form online](https://adhurimthaqi.github.io/Prompt-Engineering-Project/review/), no answers yet) | before the presentation |
| Presentation | 07.12.2026, 10:55 |
| Report and process record in my own words | 17.12.2026 |

---

## 10 · Use of AI

**Tools:** Claude (Claude Code) as a helper. `gemini-3.1-flash-lite` inside the tool,
`claude-haiku-4.5` as second model, `gemini-embedding-001` for the search.

**Claude was used for:** thinking along, code, running the tests, drafts of documents
and of the web page, the hostile and the new notes, the first reading of B3 and B4, the
comparison of the regulations, and the draft of this document.

**My part:** the choice of the project, the quality bar, the five serious mistakes, the
test method, the three scenarios and ten test notes, the strict rule, the verdicts up to
B2, and the revision plan. **Still mine to do:** the points in section 9.

**Rule I keep:** an AI is not a good judge of AI results. That is why the B3 and B4
numbers are marked until I and other students have looked at them.

---

## 11 · Where to find everything

| What | Where |
|---|---|
| Web page | <https://adhurimthaqi.github.io/Prompt-Engineering-Project/> |
| Web page as it was in Milestone 4 | <https://adhurimthaqi.github.io/Prompt-Engineering-Project/m4/> |
| Code and notebook | `Prototype/` |
| User guide and boundaries | `Product/` |
| Every prompt, word for word | `Prompt_Folder/Prompt_Log.md` |
| Decisions with dates | `Prompt_Folder/PROMPT_project_log.md` |
| Every run | `run_log.jsonl` |
| Notes | `Scenarios_and_Test_Corpus.md` |
| Milestones | `Milestone_1/` to `Milestone_5/` |
| Blind review | `Blind_Review/`, form: <https://adhurimthaqi.github.io/Prompt-Engineering-Project/review/> |
| Presentation plan and deck | `Presentation/` |

**Sources:** PROMPT H26 project brief and syllabus (Shaelom Fischer, HSLU); week 4
material (Dr. Marc Bravin, HSLU); Studienreglement Bachelor, HSLU Departement Informatik,
1 Sept 2022.
