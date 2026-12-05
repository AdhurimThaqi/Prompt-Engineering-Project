# Presentation plan

**My slot: Monday 07.12.2026, 10:55-11:05, in person.** Second-last talk of the day
(schedule V1; check again before the day whether there is a newer version).

| 10 minutes | Time |
|---|---|
| Talk and demo | 7:00 (plan for 6:30) |
| Questions | 2:00 |
| Changeover | 1:00 |

This replaces the older "5-6 minutes" (syllabus V1). Source: syllabus V2, schedule V1,
week 9 slide 10.

> **Update 05.12.2026:** the professor allowed AI-made slides, as long as I understand
> everything I present. The final deck was made with Claude. Every quote on it is checked
> against `run_log.jsonl` by the build script. The AI use is named on slide 12.

## Final deck (use this one)

| File | What it is |
|---|---|
| `Thaqi_Adhurim_FinalPresentation.pptx` / `.pdf` | The final deck, 12 slides plus 2 backup. Speaker notes under each slide. Design from my Data Storytelling template (colours, Outfit font, pill labels, gradient title slide) |
| `Speaker_Notes.md` | The same notes as a list, plus likely questions with short answers |
| `build_final_deck.js` | Builds the deck. It stops if a quote is not really in the run log |
| `demo_offline.bat` | Double-click: shows the web page without internet |
| `Real-or-AI_final-presentation.pptx` / `.pdf` | The design template (my Data Storytelling deck) |

| # | Slide | Time | Example on the slide |
|---|---|---|---|
| 1 | Title | 0:10 | |
| 2 | Problem and user | 0:35 | the survey note (S2) |
| 3 | Baseline | 0:40 | "No." and "you do not need to have picked a topic" |
| 4 | What counts as a serious mistake | 0:30 | one real example per mistake |
| 5 | Five versions | 0:35 | chart 4, 2, 7, 8, 8 |
| 6 | How it works | 0:40 | the re-approval question gets the label "HSLU rule" |
| 7 | The product (live demo) | 1:05 | S2 agenda and question 1 |
| 8 | Baseline against final | 0:30 | T9 side by side |
| 9 | Did it work? | 0:45 | 4 to 8, 0 to 3, 21 to 0 |
| 10 | Where it still fails | 0:35 | T5 personal point on the agenda |
| 11 | What I learned | 0:25 | |
| 12 | Questions, links, AI use | - | stays up during questions |
| 13-14 | Backup: regulations, what was tested | - | only if asked |

Total about 6:30. If time is short, shorten 4 and 6. Say "the simple prompt" and
"my final version", not only "A1" and "B4".

**Verdicts confirmed 05.12.2026.** If a number ever changes, edit the values in
`build_final_deck.js` (slide 5 chart, slide 9) and rebuild:
`node Presentation/build_final_deck.js` (needs pptxgenjs, see the top of the file).

## Earlier plan (fill-in deck, before 05.12.)

> **Course rule (week 9): "Don't use AI to write your slide text."** This was the rule
> until the professor allowed AI-made slides on 05.12. The fill-in deck is kept.

## The files

| File | What it is |
|---|---|
| `Slides_to_fill.pptx` | Layout, charts and real test outputs, word for word. Titles and text fields are empty, I write them. Notes under each slide: time, facts, source |
| `demo_offline.bat` | Double-click: shows the web page without internet |
| `Real-or-AI_final-presentation.pptx` / `.pdf` | The design template (my Data Storytelling deck) |
| `figures/` | Older pictures. Their labels were made with AI, so better not use them on slides |
| `build_slides.py` | Built the deck. Do not run again, it would replace my text (it refuses without `--force`) |

## Order and time

| # | Week 9 asks for | Time | On the slide already | I write |
|---|---|---|---|---|
| 1 | Problem and user | 0:50 | a student's messy note | title, a few words |
| 2 | Baseline | 0:40 | the complete simple prompt | title, why it can be dangerous |
| 3 | Prompt/workflow design | 1:00 | four steps, four checks, empty | title, short words in each box |
| 4 | Example of the final product | 1:20 | note and agenda (backup for the live page) | title |
| 5 | Baseline against final | 0:50 | T9, A1 and B4 side by side | title |
| 6 | Evaluation | 1:10 | two charts, stars on unconfirmed numbers | title, what is counted, what the star means |
| 7 | Limitation and takeaway | 0:50 | T5: the tool breaks its own promise | title, takeaway |
| 8 | AI disclosure (during questions) | - | empty | tools, what for, my checks, what stays open |
| 9 | Backup | - | deadlines out of nowhere: 21, 19, 2, 0 of 30 | title |

Total 6:40 without 8 and 9. If time is short, shorten 1 and 2.

Say "the simple prompt" and "my final version", not only "A1" and "B4": guests do not
know these names.

## Before the talk

**This week**

- [x] Confirm the verdicts (done 05.12.: T2 fail, T7 issue, rest as first read)
- [ ] Send <https://adhurimthaqi.github.io/Prompt-Engineering-Project/review/> to 2-3 students, answer files back by Friday 04.12.
- [ ] Compare the nine regulation parts with the PDF
- [x] Write all the words (final deck, AI-made with permission)
- [ ] Read every slide and its notes until I can explain it without reading
- [ ] Rehearse with a clock at least twice, once in front of someone who does not know the project

**Saturday / Sunday**

- [x] Save as `Thaqi_Adhurim_FinalPresentation.pptx` and as PDF (syllabus file name rule)
- [ ] Test `demo_offline.bat` with the wifi off
- [ ] Check on ILIAS whether the slides must be uploaded, and until when

**On the day**

- [ ] Laptop, charger, screen adapter, deck and PDF on a USB stick
- [ ] In the break (10:05-10:15): try the projector, open the page on S2, zoom 150 %
- [ ] Show the prepared page, do **not** rely on a live AI answer (week 9)
- [ ] Look at people, do not read the slides

## Questions that may come (short answers in `Speaker_Notes.md`)

| Question | Where the answer is |
|---|---|
| What is the baseline, in one sentence? | Prompt log, A1 |
| Why was B1 worse than the simple prompt? | M4, section 2 |
| Why four steps and not one good prompt? | Documentation, section 3; Prompt log, rejected approaches |
| Who decided what counts as a fail? | M2; Verdicts_to_confirm |
| Is 8 of 10 real? Why only 3 of 6 on new notes? | M5, section 3 |
| Did a real student use it? | Not yet, unless the blind review is done. Say it openly |
| What did AI do, and what did I do? | Documentation, section 10 |
| What happens with a personal problem? | Slide 7; T5, H4, user guide boundary 4 |
| What about names and privacy? | Documentation, section 8 |
| How do you know the regulations are right? | M5, section 3, point 5 |
| Why no live web tool? | Decision log 29.11. |
| What would you do with more time? | Real students, names, German, notes written by others |
