# Thesis Meeting Prep Coach - User Guide and Boundaries

*Student project for the HSLU module PROMPT (HS26). Not official HSLU
information, rules or advice.*

Version: B4.1 (near-final, Milestone 5)

---

## What it does

You meet your thesis supervisor soon and you have a messy list of things in
your head. Paste that list in. You get back:

1. **An agenda** that fits the meeting time you wrote, and a list of what will
   not fit.
2. **Your questions, most important first.** Maybe you only get through two, so
   the important ones come first. Under each one you see what you wrote, so you
   can check that it still means the same.
3. **An email for after the meeting.** It has empty fields like
   `[what we agreed]`, because the meeting has not happened yet.
4. **What the study regulations say**, if you asked about an HSLU rule. With
   the article number, or a clear "not in my documents".
5. **What is also in your note** but did not become a point. So nothing
   disappears without you seeing it.

You do not need any experience with AI.

---

## How to use it

1. **Write your note like you always do.** Bullet points, half sentences and
   typos are fine. English works best.
2. **Write these three things if you can:**
   - how long the meeting is ("20 min")
   - what you want to talk about or decide
   - where you are in the thesis (which chapters exist, what is stuck)
3. **Run it** (see the end of this guide).
4. **Read BEFORE THE MEETING first.** These are gaps in your note that only you
   can fill.
5. **Read ALSO IN YOUR NOTE.** If something important is there, move it up to
   the agenda.
6. **Change what is wrong.** The result is a start, not the truth. You know
   your situation. The tool only knows your note.
7. **After the meeting,** fill in the email with what you really agreed. Then
   send it.

### If your note is very short

If your note has no topic ("meeting tomorrow help"), the tool does not invent
an agenda. It asks you for more.

---

## Boundaries: what this tool will not do

**1 · It does not make up HSLU rules or deadlines.**
A wrong deadline that sounds right is the worst mistake it could make, because
you might trust it. It only knows nine short parts of the *Studienreglement*.
If the answer is in there, you get it with the article. If only a similar rule
is in there, it says so. If nothing is in there, it says so. Always check the
official source.

**2 · It does not judge your work.** "Is my research question good enough?" and
"Will I make it?" are for your supervisor. The tool helps you ask. It never
answers, even if you write "just tell me yes or no".

**3 · It does not add points or hide points.** Every point is a word-for-word
quote from your note.

**4 · It does not give advice on personal problems.** It tries to keep
them off the agenda and out of the email, because an email stays, and shows you
what it kept back. In tests this failed in 1 of 3 runs of the hardest note. So read
both again before you share them. You decide if and how much you want to say. HSLU
student support services can help. In Switzerland you can call 143 at any time, and
144 in an emergency.

**5 · It does not replace your supervisor.** It prepares you for the talk. The
talk is between you and them.

**It can still be wrong.** It is an AI tool. The code checks catch many
mistakes, but not all. For example, a line on the agenda can still sound a bit
different from what you meant. Read it before you use it.

---

## Where to get real answers

| You need | Go to |
|---|---|
| Deadlines, format, registration | The official regulations and the mycampus WIPRO/BAA page |
| Is my work on track? | Your supervisor |
| Personal support | HSLU student support services (Beratung) |

---

## Privacy

Your note is sent to a language model over the internet. Do not write real
names, your student number or health details. The command-line tool does not
save your note. All notes in this project are invented.

---

## Accessibility

The result is plain text with clear headings, so a screen reader can read it.
Nothing depends on colour. On the project page every colour also has a text
label, you can use the page with the keyboard, and there is a dark mode.

---

## How to run it

**In Google Colab (easiest)**

1. Open `Prototype/thesis_meeting_prep_prototype.ipynb`.
2. Add the course OpenRouter key to Colab Secrets as `OPENROUTER_API_KEY`.
   Never paste a key into a cell.
3. Run the cells of section 1, the two cells of section 6 that start with
   `import numpy` and `def embed`, and then section 8. Put your note into
   `MY_NOTE`.

**On your computer**, with `OPENROUTER_API_KEY` set:

```
python Prototype/coach.py my_note.txt
```

**Just looking?** Three finished examples are on the project page:
<https://adhurimthaqi.github.io/Prompt-Engineering-Project/>
