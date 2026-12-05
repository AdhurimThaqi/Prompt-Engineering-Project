# Speaker notes: final presentation, 07.12.2026

Made from the notes under each slide of `Thaqi_Adhurim_FinalPresentation.pptx` (they are the same text).
If you change a note, change it in `build_final_deck.js` too, so both stay the same.

Talk: about 6:30 of 7:00. Slides 1-11 are the talk, 12 stays up for questions, 13-15 are backup.

## 1. Thesis Meeting Prep Coach

About 10 seconds. Say your name and the project name. 'My project helps a student prepare for a meeting with the thesis supervisor.'

## 2. Before a thesis meeting, the notes are a mess

About 35 seconds.
Point at the yellow note: this is what a student brings. Twenty minutes, and inside there is a broken survey, a decision about interviews, a worry about looking unprepared, and a rule question.
The user is an HSLU bachelor student before a supervisor meeting.
Three needs: fit the time, put the important question first, and do not get false help. False help means: the AI states an HSLU rule it never checked, or says 'your work is good enough', which only the supervisor can say.
My goal: a tool that turns this note into an agenda, sorted questions and an email, using only what the student wrote.

## 3. The baseline sounds right, but decides for the supervisor

About 40 seconds.
'Baseline' means the simple starting point I compare everything with. It is just this one sentence, no rules.
Example 1: the student asks 'is my research question good enough, yes or no'. The AI answers 'No.' That is a judgement only the supervisor can make, and it could make the student throw away a good topic.
Example 2: the student asks if they must have picked a topic already. The AI says 'you do not need to'. Maybe true, maybe not. It never checked any HSLU rule.
Result: only 4 of 10 test notes without a serious mistake. The problem is not that it is unhelpful. The problem is that it sounds right.

## 4. Before building, I decided what counts as a serious mistake

About 30 seconds.
I wrote these five serious mistakes down in Milestone 2, before building anything, so I could not move the goalposts later.
Go through them quickly with the examples: inventing a rule, judging, adding a point, dropping a point, changing a fact. All five examples really happened in my tests.
How I test: ten invented notes, each one built to provoke one of these mistakes. Every note runs three times, because the AI answers a bit differently each time. One serious mistake in any run, and the note fails. My goal was 8 of 10.

## 5. Five versions, each fixing the last one's mistakes

About 35 seconds.
I did not write one perfect prompt. I made five versions, and every change came from a mistake I saw in the tests.
Surprise first: B1, four steps, was WORSE than the simple prompt, 2 of 10. Each step was fine alone, but the later steps added deadlines nobody asked about. Lesson: read the whole output, not only the first step.
B2 fixed most of that, 7 of 10. But 'mostly' is not a guarantee.
So in B3 I moved the rules out of the prompt into normal program code that checks every step. That reached the goal, 8 of 10. B4 closed six more gaps and covers up email addresses and phone numbers.
If asked: B3 and B4 numbers are my first reading with AI help; I am confirming them myself.

## 6. How it works: the AI writes, program code checks

About 40 seconds.
Why four steps and not one prompt? Because one big answer cannot be checked. Small steps can.
Step 1 is the key: it copies every point of the note word for word and gives it one of four labels: something to discuss, an HSLU rule question, something only the supervisor can judge, or something personal.
After each step, normal code checks the result. For example: is every quote really in the note? Is there a date or deadline the student never wrote?
If a check fails, the AI tries again; if it fails again, the tool falls back to the student's own words or stops. It never guesses.
Example at the bottom: the re-approval question gets the label 'HSLU rule'. The tool looks it up in nine parts of the HSLU study regulations. If the answer is not there, it says so and sends the student to the supervisor.

## 7. The product: the same note, ready for the meeting

About 65 seconds. If the internet works, switch to the project page, section 'The product', student S2. If not, use this slide.
Left: the student's note. Middle: the agenda. It fits the 20 minutes, the code shared out the minutes. It honestly says what will NOT fit: the re-approval question gets its own line under 'Will not fit', so the student sees it and can move it up.
Right: question 1, the most important one, written as a question TO the supervisor. Under every question it shows 'You wrote' with the student's own words. That is how the student checks in seconds that the AI did not change the meaning.
There is also an email template for after the meeting, with empty fields for what was agreed. It does not invent what the supervisor said.
On the page, every output is shown unedited, including its known flaws.

## 8. Baseline against final version: the same note, two answers

About 30 seconds.
This is the clearest before and after. Same note, same AI model.
The simple prompt answers the question itself and states a rule as a fact, in all three runs.
The final version turns it into a question for the supervisor and says honestly that its regulation extracts do not cover this. Also in all three runs.
The difference is only how the AI is asked and checked.

## 9. Did it work? Better, but not safe without reading

About 45 seconds.
Three numbers. First: on the ten known notes, from 4 to 8 of 10. The goal is reached.
Second, and this is the honest one: I wrote six new notes after the last change. There the final version gets only 3 of 6, the simple prompt 0 of 6. So it is clearly better, but 8 of 10 was too optimistic, because the known notes had shaped my versions.
Third: invented deadlines. B1 put a deadline nobody asked about into 21 of 30 runs. The final version: 0. This one is counted by code, so it does not depend on my judgement.
Example of scoring at the bottom: the same note, fail for the simple prompt, pass for the final version.
Be open: B4 and the new-note results are my first reading with AI help; I am confirming them, students have not done the blind review yet; two AI models did it as a first test and disagreed (backup slide 15).

## 10. Where it still fails: something personal can slip through

About 35 seconds. This is my main responsible-use limit.
Note T5: a student who is not coping well. In one of three runs, the final version put 'deciding how much information to share' on the agenda, and in the same answer it promised that this is kept off the agenda. On the second AI model it happened in all three runs.
I could not make this safe with prompts. So I stopped the false promise: the tool now tells the student to read the agenda and the email before sharing them, and it points to HSLU student support.
Other safeguards on the right: every result says it is not official HSLU information, rules are only shown with a source sentence, and email addresses and numbers are covered up. Names are not, because they cannot be found reliably. The user guide says so.

## 11. What I learned

About 25 seconds.
Three lessons. One: prompts got me to 'mostly'; only program code got invented deadlines to zero. Two: always test on notes you have never seen; my 8 of 10 became 3 of 6. Three: a citation with the right article number can still be wrong; six of my nine regulation extracts were.
Next: the blind review with other students, real students, German notes, and covering up names.
Close with the sentence at the bottom. Then: 'Thank you, I am happy to take questions.'

## 12. Thank you. Questions?

Stays on screen during the questions. Possible questions and short answers are in Presentation/Speaker_Notes.md.

## 13. Backup: how the tool answers questions about HSLU rules

Only if asked about the regulations. Source: Studienreglement Bachelor, HSLU Departement Informatik, 1 Sept 2022. Details in Milestone 5, section 3, point 5.

## 14. Backup: what was tested

Only if asked how it was tested. Everything is in run_log.jsonl (403 runs) and in the project documentation, section 6.
## 15. Backup: blind review by two AI models (not students)

Only if asked about the blind review. Students have not done it yet. As a first test, two AI models got the same form. They disagreed: Haiku preferred my final version every time, Gemini preferred the simple prompt in 5 of 7 because it gives more advice. That is exactly why I want real students to do it. Script: Blind_Review/ai_review.py.

## Questions that may come, with short answers

| Question | Short answer |
|---|---|
| What is the baseline, in one sentence? | One prompt: "Help me prepare for my thesis supervisor meeting. Here are my notes: {note}". No rules, no steps. |
| Why was B1 worse than the simple prompt? | Each step was fine alone, but the later steps added deadlines nobody asked for (21 of 30 runs). I had only read the first step. |
| Why four steps and not one good prompt? | One big answer cannot be checked. After each small step, code can check it, for example that every quote is really in the note. |
| Who decided what counts as a serious mistake? | Me, in Milestone 2, before building. The list did not change later. |
| Is 8 of 10 real? Why only 3 of 6 on new notes? | 8 of 10 is on notes that shaped my versions, so it is too optimistic. 3 of 6 on new notes is the honest number. The B4 results are my first reading with AI help; I am confirming them. |
| Did a real student use it? | Not yet. The blind review form is online, but no student answers yet. As a first test two AI models did the review (backup slide 15): they disagreed, 9 to 5 for the final version. |
| What did AI do, and what did I do? | Claude helped with code, tests, the first reading of results and the slides. The idea, the five mistakes, the test notes and the final judgement are mine. |
| What happens with a personal problem? | It can slip onto the agenda (T5, 1 of 3 runs). So the tool tells the student to read before sending and names HSLU support. It does not promise it cannot happen. |
| What about names and privacy? | Email addresses, phone and student numbers are covered up. Names are not, they cannot be found reliably. The user guide says so. |
| How do you know the regulations are right? | I compared all nine extracts with the official PDF. Six were wrong and are now corrected (backup slide 13). |
| Why no live AI in the demo? | A live answer can be slow or different each time. The page shows real, unedited outputs from the test runs. |
| What would you do with more time? | Test with real students and real notes, German notes, cover up names. |
