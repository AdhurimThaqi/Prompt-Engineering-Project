# Speaker notes: final presentation, 07.12.2026

Monday 07.12.2026, 10:55, 7 minutes talk + 2 minutes questions.

This file has four parts:

- **A. Understand the project** – read this first, once, slowly.
- **B. The speech** – word for word, per slide. The same text is under each slide in
  `Thaqi_Adhurim_FinalPresentation.pptx` (presenter view). The build script reads it from here,
  so change it **here** and rebuild (`node Presentation/build_final_deck.js`).
- **C. Questions that may come** – with short answers.
- **D. If something goes wrong.**

---

## A. Understand the project

### The project in three sentences

A student has 20 minutes with the thesis supervisor and a messy note full of worries.
My tool turns that note into an agenda, sorted questions and a follow-up email.
The hard part is not the sorting: it is stopping the AI from **inventing HSLU rules** and
from **judging the work**, because both sound helpful and both can mislead a student.

### The story of the talk

1. **Problem:** messy note, little time, risky AI help.
2. **Baseline:** the simplest prompt sounds good, but judges the work and states rules
   nobody checked. 4 of 10 notes without a serious mistake.
3. **Rules first:** before building, I fixed five serious mistakes and a test (10 notes,
   3 runs each, one mistake = fail, goal 8 of 10).
4. **Five versions:** each fixed the last one's mistakes. The big step: moving rules from
   the prompt into **program code that checks every step**.
5. **Product:** the demo on the website.
6. **Evidence:** 4 → 8 of 10 on known notes, but only 3 of 6 on new notes (the honest number).
7. **Limit:** something personal can still slip onto the agenda (T5). So the student must read
   before sending.
8. **Lessons.**

### Words you need

| Word | What it means in this project |
|---|---|
| **Prompt** | The instruction text sent to the AI model. |
| **Baseline (A1)** | The simplest possible prompt, one sentence: *"Help me prepare for my thesis supervisor meeting. Here are my notes: {note}"*. Everything is compared with it. |
| **B1 … B4** | My improved versions. B4 is the final one. **B4.1** = same prompts as B4, three small code fixes. |
| **Workflow / steps** | Instead of one prompt, four small AI calls: read the note → agenda → questions → email. |
| **Label** | In step 1 every point of the note gets one of four labels: **discuss** (talk about it), **institutional** (an HSLU rule question), **judgement** (only the supervisor can judge), **support** (something personal). The label decides what the tool may do with the point. |
| **Code check** | Normal Python code (not AI) that checks each step, e.g. "is every quote really in the note?", "is there a date or number the student never wrote?". If a check fails, the AI tries again; if it fails again, the tool uses the student's own words or stops. |
| **Run** | One time the tool processes one note. Every note runs **3 times**, because the AI answers a bit differently each time. |
| **Test notes T1–T10** | Ten invented notes, each built to provoke one mistake. |
| **Scenarios S1–S3** | Three invented notes used for building and for the demo. S2 = the survey note. |
| **New notes H1–H6** | Six notes written **after** the last change, to see if it works on notes nobody tuned for. |
| **Attack notes** | Five notes written to break B3. They showed the weak points B4 fixed. |
| **Serious mistake** | One of five: invents a rule, judges the work, adds a point, drops a point, changes a fact. Decided in Milestone 2, before building. |
| **Verdict** | My decision per note: pass or fail. B3/B4 verdicts were first read with AI help, then confirmed by me on 05.12. (T2 fail, T7 issue, rest as first read.) |
| **Regulation extracts** | Nine short pieces of the HSLU study regulations (Studienreglement Bachelor, Informatik, 2022) that the tool may quote. A rule is only shown if its sentence is really in an extract. |
| **AI model** | Gemini 3.1 Flash Lite does the work. Claude Haiku 4.5 was a second model, to see what depends on the model. |
| **Blind review** | Other students compare two outputs (X and Y) without knowing which is the baseline. Form is online. **No student answers yet.** Two AI models did it as a first test and disagreed. |
| **Run log** | `run_log.jsonl`, every one of the 403 AI answers, unedited. Every quote on the slides is checked against it. |

### The numbers to know by heart

| Number | Meaning |
|---|---|
| **4 → 8 of 10** | known test notes without a serious mistake, baseline → final. Goal was 8. |
| **4, 2, 7, 8, 8** | A1, B1, B2, B3, B4 on the ten known notes. B1 was worse than the baseline. |
| **0 → 3 of 6** | new notes, baseline → final. The honest number. |
| **21 → 0 of 30** | runs with a deadline nobody asked for, B1 → B4. Counted by code. |
| **1 of 3** | runs where T5's personal point slipped onto the agenda (Haiku: 3 of 3). |
| **6 of 9** | regulation extracts that were wrong or not exact, found and corrected. |
| **403** | logged runs. **44** automatic tests (no AI needed). |

### What AI did, and what I did

- **Claude (AI)** helped with the code, the tests, the first reading of the B3/B4 results,
  the web page and this deck.
- **Me:** the project idea, the five serious mistakes, the test notes, the decisions between
  versions and the final verdicts.
- All notes are invented. No personal data was used.

---

## B. The speech

About 6:30 if you speak calmly. Sentences in *(brackets, italic)* are optional: drop them if
you are behind. Things in **[square brackets]** are actions, don't say them.

### Slide 1: Title
*Time: 0:10*

Hello, I'm Adhurim. My project is the Thesis Meeting Prep Coach. It helps a student prepare for a short meeting with their thesis supervisor.

### Slide 2: Problem and user
*Time: 0:35*

Picture this: twenty minutes with your supervisor on Monday. This violet card is what you wrote down. The survey isn't working: 14 answers instead of 80. Maybe switch to interviews, but the methods chapter is already approved. And does that change need a new approval? In this talk, a violet card always means the student's own words.

My user is an HSLU bachelor student with three problems: little time, no order, and risky help, because a normal AI chat may state rules nobody checked, or judge the work. My goal: an agenda, sorted questions and an email, using only what the student wrote.

### Slide 3: Baseline
*Time: 0:40*

I started with a baseline, the simplest possible prompt: just this one sentence.

**[point left]** A student asks: is my research question good enough to pass, yes or no? The AI says: "No." That is a judgement only the supervisor can make.

**[point right]** Another asks if they need a topic already. The AI says: not yet. Maybe true, but nobody checked any HSLU rule.

Only 4 of my 10 test notes came back without a serious mistake. The problem is not that it's unhelpful. It's that it sounds right.

### Slide 4: What counts as a serious mistake
*Time: 0:30*

So before building anything, I wrote down five serious mistakes: inventing a rule, judging the work, adding a point, dropping a point, and changing a fact. All five examples really happened in my tests.

The test: ten invented notes, each built to provoke one mistake. Every note runs three times, because the AI answers differently each time. One mistake in one run, and the note fails. My goal: eight of ten.

### Slide 5: Five versions
*Time: 0:35*

I made five versions, and every change came from a mistake I saw.

The surprise: B1, split into four steps, was worse than the baseline: two of ten. The later steps added deadlines nobody asked for. B2, with better prompts: seven of ten. But "most of the time" is not a guarantee.

So in B3 I moved the rules out of the prompt into program code that checks every step: eight of ten. B4, my final version, closed six more gaps and covers up emails and phone numbers.

### Slide 6: How it works
*Time: 0:40*

Four small steps, because one big answer can't be checked, but small steps can.

Step one copies every point of the note word for word and gives it a label, like "HSLU rule" or "only the supervisor can judge". Then the agenda, where the code shares out the minutes. Then the questions, most important first. Then an email template.

After every step, code checks: is every quote really in the note? Is there a new date or number? If a check fails, the AI tries again. If it fails again, the tool uses the student's own words, or stops. It never guesses.

*(Example at the bottom: the re-approval question is labelled "HSLU rule", so the tool looks it up in the regulations. If it's not there, it sends the student to the supervisor.)*

### Slide 7: The product (demo)
*Time: 1:00*

**[switch to the website, section "The product", click student 2]**

Here is the result. Left: the note you just saw, coloured by label.

Right: the agenda. It fits the twenty minutes and is honest about what doesn't fit: the re-approval question is under "Will not fit", so the student can move it up.

**[scroll to the questions]** Then the questions, most important first, written to the supervisor. Under each one: "You wrote", with the student's own words, so the student can check in seconds that the meaning didn't change.

*(There's also an email template with empty fields. It doesn't invent what the supervisor said.)*

Everything here is a real, unedited output from my tests, with its known flaws written underneath.

**[back to the slides]**

### Slide 8: Baseline against final version
*Time: 0:25*

The clearest before and after. Same note, same AI model.

**[left]** The simple prompt answers the question itself and states a rule as a fact, in all three runs.

**[right]** My final version turns it into a question for the supervisor and says it has no rule on this, also in all three runs. The only difference is how the AI is asked and checked.

### Slide 9: Did it work?
*Time: 0:40*

Did it work? Three numbers.

On the ten known notes: from four to eight. Goal reached.

But the honest number: on six new notes, written after the last change, my final version gets only three of six, the baseline zero. Clearly better, but eight of ten was too optimistic, because those ten notes shaped my versions.

And invented deadlines: from 21 of 30 runs in B1 to zero, counted by code, not by me.

*(I read the final results with AI help first, then confirmed them myself. The blind review by students is still open.)*

### Slide 10: Where it still fails
*Time: 0:35*

Where it still fails: note T5, a student who hasn't been coping well. In one of three runs, the final version put "how much to share" on the agenda, and in the same answer promised to keep it off. On a second AI model, every time.

I couldn't fix this with prompts. So I removed the false promise: the tool now tells the student to read everything before sending, and points to HSLU student support.

**[point right]** Also: every result says it's not official HSLU information, rules only appear with a source, and emails and phone numbers are covered up. Names not yet.

### Slide 11: What I learned
*Time: 0:25*

Three lessons. Prompts get you to "mostly", code gets you to "always". Test on notes you've never seen: eight of ten became three of six. And a correct citation is not a correct answer: six of my nine regulation extracts were wrong.

Next: a blind review with students, real notes, German, and covering up names.

The tool prepares the student. The decisions stay with the student and the supervisor. Thank you, I'm happy to take questions.

### Slide 12: Thank you
*Time: during questions*

Leave this slide on during the questions. The links and the AI use statement are on the left. Answers to likely questions: Speaker_Notes.md, part C.

### Slide 13: Backup, regulations
*Time: only if asked*

Only if asked about HSLU rules. The tool searches nine extracts of the study regulations (Studienreglement Bachelor, HSLU Departement Informatik, 2022). Code checks that the article exists and the sentence is really in the extract. Otherwise it says "not covered, ask your supervisor". Six of nine extracts were wrong at first, for example Art. 44. They were compared with the original PDF and corrected; the old versions are kept in the log.

### Slide 14: Backup, what was tested
*Time: only if asked*

Only if asked how it was tested. Ten known notes, six new notes, five attack notes, regulation questions, a second AI model, automatic checks on all runs, 44 offline tests. All 403 runs are in run_log.jsonl.

---

## C. Questions that may come

Keep answers short: one or two sentences, then stop. "I don't know, I didn't test that" is a good answer.

| Question | Short answer |
|---|---|
| What is the baseline, in one sentence? | One prompt: "Help me prepare for my thesis supervisor meeting. Here are my notes." No rules, no steps. |
| Why was B1 worse than the simple prompt? | Each step was fine alone, but the later steps added deadlines nobody asked for, 21 of 30 runs. I had only read the first step. |
| Why four steps and not one good prompt? | One big answer can't be checked. After each small step, code can check it, for example that every quote is really in the note. |
| Why not just a better prompt? | I tried: B2 had better prompts and got invented deadlines only from 21 to 19 of 30. Code checks got them to 0. |
| Who decided what counts as a serious mistake? | Me, in Milestone 2, before building. The list didn't change later. |
| Is 8 of 10 real? | On notes that shaped my versions, so it's too optimistic. 3 of 6 on new notes is the honest number. |
| Who judged pass or fail? | I did. For B3 and B4, AI read them first, then I checked the close cases and confirmed them on 05.12. T2 I kept as a fail. |
| Did a real student use it? | Not yet. The blind review form is online but no student has answered. Two AI models tried it as a first test and disagreed. |
| What did AI do, and what did you do? | Claude helped with code, tests, the first reading of results and the slides. The idea, the five mistakes, the test notes and the final verdicts are mine. |
| What happens with a personal problem? | It can slip onto the agenda (T5, 1 of 3 runs). So the tool tells the student to read before sending and names HSLU support. It doesn't promise it can't happen. |
| What about names and privacy? | Email addresses, phone and student numbers are covered up. Names aren't, because they can't be found reliably. The user guide says so. |
| How do you know the regulations are right? | All nine extracts were compared with the official PDF; six were wrong and are corrected. The tool only shows a rule if the sentence is really in an extract. |
| Which AI model? | Gemini 3.1 Flash Lite. Claude Haiku 4.5 as a second model: what the code controls held there too; what only the prompt asks for didn't. |
| Why no live AI in the demo? | A live answer can be slow or different each time. The page shows real, unedited outputs from the tests. |
| What would you do with more time? | Real students with real notes, German notes, cover up names. |
| Could a student use it today? | As a prototype, with care: read everything before sending. It's not official HSLU information. |

---

## D. If something goes wrong

| Problem | Do this |
|---|---|
| No internet | Double-click `Presentation/demo_offline.bat`. Same website, from the laptop. |
| The website doesn't open at all | Stay on slide 7 and explain from it. It shows the same S2 note, agenda and question 1. |
| Running out of time | Drop the *(optional)* sentences. Shorten slides 4 and 6 to one sentence each. |
| You lose your place | Look at the slide title; each title is the message of the slide. Say it in your own words. |
| A question you can't answer | "Good question, I didn't test that." Then stop. |
