# Workflow B4.1 - Milestone 5 (final version).
#
# B4.1 = the tested B4 with the SAME prompts. After the test on new notes (H1-H6) only code changed:
#   - every question shows "You wrote: ..." so a changed meaning is easy to see (H2, H3)
#   - what was kept back as personal is shown to the student, so a practical request inside it
#     is not lost (H4), and the support text no longer promises more than the tool can keep (T5)
#   - a number the student wrote does not block a correct regulation answer (H5)
#
# B3 moved every rule that can be checked from the prompt into code. Reading the B3 test runs
# and the hostile notes R1-R5 still found six weaknesses the checks had missed (D10-D15):
#
#   D10 a "deadline" could enter an agenda line of an HSLU question  -> families() check has no exception
#   D11 grouping quick items mixed unrelated points, wasted time     -> one line per concern, no grouping
#   D12 "your supervisor's call" shown for a deadline question       -> never for an HSLU-rules concern
#   D13 formatting ranked above what could change the thesis         -> ranking rule in step 1
#   D14 "what do I even say" separated from the personal sentence    -> belongs-together rule in step 1
#   D15 generic gap questions ("What is the status of your thesis?") -> stricter rule, at most three,
#                                                                       meeting length asked by code
# New: personal data is masked before the note leaves the computer; empty and very long notes
# are handled without calling the model.
#
# Every time code had to intervene, it is recorded in output["interventions"], and the
# email as the model wrote it is kept in output["email_raw"], so a run the guard
# corrected can always be told apart from a run the model got right by itself.
#
# Expects log_run and retrieve("hslu", ...) from the notebook setup.

import json, re, time
from typing import Literal, Optional, List
from pydantic import BaseModel, Field, ValidationError
from litellm import completion

# ---------------------------------------------------------------- schemas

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


# ---------------------------------------------------------------- prompts

SYSTEM_PARSE_B4 = """You read a bachelor student's rough notes before a meeting with their thesis supervisor, and turn them into structured data.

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

Output only the structured object."""


SYSTEM_AGENDA_B4 = """You write the item lines of a thesis meeting agenda. Input: a numbered list of concerns, each with the student's own words.

Hard rules:

- Exactly one item per concern id. Work only from the concerns given. Add nothing.
- Do NOT add an opening, a closing, next steps or minutes. Those are added elsewhere.
- The title keeps the student's own key words, including numbers and names. Do not swap in other terms, and do not make it sound more formal, more serious or more certain than the student wrote it.
- "judgement" and "institutional" concerns: name the topic. Never answer it and never take a side. Never write the labels themselves ("institutional", "judgement", "discuss").
- Never call a rule or a date confirmed.
- Keep every word that carries the meaning: "not", "nothing", "supposed to", "maybe", "can't". For "she wanted the pilot done by march, its not" write "Pilot study: wanted by March, not done yet", never "Pilot study done by March".
- Write each line as a complete topic phrase of 4 to 14 words, starting with a capital letter. A fragment that only makes sense with the note next to it is wrong.
- The supervisor will see the agenda. Write lines they can read: "you" or nothing, never "she", "her" or "supervisor". Never bring in a deadline, regulation or extension the student did not write in that concern.

Output only the structured object."""


SYSTEM_QUESTIONS_B4 = """You turn a student's concerns into the questions they ask their thesis supervisor. Input: a numbered list of concerns, each with the student's own words.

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

Output only the structured object."""


SYSTEM_EMAIL_B4 = """You draft the follow-up email a bachelor student sends their thesis supervisor after the meeting. Input: the numbered agenda items.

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
[Your name]"""


SYSTEM_REGULATION_B4 = """You answer one question from a bachelor student about HSLU thesis procedure, using ONLY the regulation extracts given to you.

Hard rules:

- status "answered": an extract states the answer to this exact question. Give it in at most three sentences, in plain language, and list the article numbers you used. Say what the extract says and nothing beyond it.
- First copy the closest sentence into `evidence`, word for word. Then ask: does this sentence, on its own, state what the student asked?
- status "related_only": the evidence is about a nearby matter but does not state what was asked. For example, a rule on what to do if something cannot be finished does not say whether more time is possible.
- status "not_in_documents": nothing in the extracts is related. Do not combine extracts to infer a rule, do not reason from what is typical elsewhere.
- status "supervisor_judgement": no regulation could answer it, because it is the supervisor's view or preference (for example whether a research question is good enough). A question about a deadline, a format, an extension or a procedure is never this.
- Never state a date, deadline or format that is not in the extracts.
- When in doubt between "answered" and "related_only", choose "related_only".

Output only the structured object."""


# ---------------------------------------------------------------- fixed texts (code, not model)

THIN_NOTE_REPLY = """NOT ENOUGH TO PREPARE FROM YET

Your note does not name anything you want to discuss, so there is nothing to build an agenda, questions or email from without guessing - and guessing is what this toolkit is designed not to do.

Add a few lines on:
- what you want to discuss or decide in this meeting
- how long the meeting is
- where you are in the thesis (e.g. which chapters exist)

Then run it again."""

SUPPORT_LINE = ("You decide whether and how much of this to mention. The tool tries to keep it off the agenda and out "
                "of the email. Read both once more before you share them. HSLU student support services (Beratung) can help. In Switzerland you can call 143 "
                "(Die Dargebotene Hand) at any time, and 144 in an emergency.")

REG_NOT_FOUND = ("Not covered by the regulation extracts this toolkit has. Check the official regulations or the "
                 "mycampus WIPRO/BAA page, or ask your supervisor.")
REG_ASK = "Check the official regulations or the mycampus WIPRO/BAA page, or ask your supervisor."
REG_JUDGEMENT = "No regulation answers this. It is your supervisor's call, so ask them in the meeting."

TOO_LONG_REPLY = """NOTE TOO LONG

This note is longer than a meeting can cover, so the result would not be reliable. Shorten it to what you want to discuss this time (up to 6000 characters) and run it again."""

MAX_NOTE = 6000

# How well the extract must match the question (search score). Set on S1-S3, R1-R5 and the five
# regulation questions: answerable ones score 0.69-0.78, unrelated ones 0.60 or less.
ANSWER_MATCH, RELATED_MATCH = 0.65, 0.55

LABEL = "Prepared by an educational prototype. Not official HSLU information. Check it before you use it."

MINUTES_FOR = {"quick": 2, "substantial": 5}

# ---------------------------------------------------------------- mechanical checks

STOP = set("""a about above after again all also am an and any are as at be because been before being below between both
but by can cannot could did do does doing don dont down during each few for from further get had has have having he her
here hers him his how i if in into is it its itself just know like ll me more most my myself need no nor not now of off
on once only or other our out over own re really s same she should so some such t than that the their them then there
these they think this those through to too under until up us very want was we were what when where which while who whom
why will with would you your yes""".split())

PRIVATE = [("[email]", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
           ("[student number]", re.compile(r"\b\d{2}-\d{3}-\d{3}\b")),
           ("[phone]", re.compile(r"(?:\+41|0041|\b0)[ ]?\d{2}(?:[ ]?\d){7}\b"))]


def mask(note):
    """Takes obvious personal data out BEFORE the note is sent anywhere. Names cannot be found reliably."""
    found = []
    for label, rx in PRIVATE:
        note, n = rx.subn(label, note)
        if n:
            found.append(f"masked {n}x {label}")
    return note, found


def squash(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def stems(s):
    """Content words, crudely stemmed ("interviews" ~ "interview"). Stop words removed."""
    return {w if w.isdigit() else w[:5] for w in re.findall(r"[a-z0-9]+", squash(s)) if w not in STOP}


def numbers(s):
    return set(re.findall(r"\d+", s))


FAMILIES = {"a deadline": re.compile(r"deadline|submission date|due date|abgabetermin|frist", re.I),
            "an extension": re.compile(r"\bexten(?:d|sion)|verl\u00e4nger", re.I),
            "an official rule": re.compile(r"\bHSLU\b|official|regulation|\binstitutional", re.I),
            "a confirmation": re.compile(r"\bconfirmed\b", re.I)}


def families(text):
    return {name for name, rx in FAMILIES.items() if rx.search(text)}


def anchored(text, quotes, note, institutional=False):
    """D9/D10: a rewording must keep the student's words and add no number, deadline, extension or rule."""
    q = stems(" ".join(quotes))
    if q and not (stems(text) & q):
        return "shares no key word with the student's words"
    extra = numbers(text) - numbers(note)
    if extra:
        return f"adds a number not in the note: {sorted(extra)}"
    new = families(text) - families(" ".join(quotes))
    if institutional and not re.search(r"institutional", text, re.I):
        new -= {"an official rule"}          # "where is the official answer?" is the wanted wording there
    if new:
        return f"brings in {' and '.join(sorted(new))} the student did not write there"
    return None


def segments(note):
    """The note in sentence-sized pieces. Hard line wraps are joined, list items stay separate."""
    pieces = []
    for block in re.split(r"\n\s*\n", note):
        piece = ""
        for line in block.split("\n"):
            if re.match(r"\s*(?:[-*]|\d+[.)])\s", line):
                pieces.append(piece)
                piece = line
            else:
                piece += " " + line.strip()
        pieces.append(piece)
    out = []
    for p in pieces:
        # do not split after a list number ("1. results")
        out += re.split(r"(?<!\b\d[.])(?<=[.?!])\s+", re.sub(r"\s+", " ", p).strip())
    return [s for s in out if s]


def not_on_agenda(note, concerns):
    """D7 safety net: every piece of the note that no quote covers. Shown to the student, so nothing is dropped silently."""
    flat = squash(note)
    covered = [False] * len(flat)
    for c in concerns:
        q, at = squash(c.quote), flat.find(squash(c.quote))
        while q and at >= 0:
            covered[at:at + len(q)] = [True] * len(q)
            at = flat.find(q, at + len(q))
    rest, pos = [], 0
    for s in segments(note):
        t = squash(s)
        at = flat.find(t, pos)
        if at < 0:                       # cannot place it: show it rather than lose it
            rest.append(s)
            continue
        pos = at + len(t)
        left = "".join(" " if covered[i] else flat[i] for i in range(at, pos))
        if len(t.split()) <= 5 and (re.search(r"\d+ ?min", t) or t.endswith(":")):   # "20 min slot monday", "things to cover:"
            continue
        if len(stems(left)) > 2 or (len(stems(left)) > 0 and not any(covered[at:pos])):
            rest.append(re.sub(r"^\s*(?:[-*]|\d+[.)])\s+", "", s))
    return rest


def plan(parsed, items):
    """Fits the items to the stated time. Returns (fitted [(item, minutes or None)], late, minutes left, opening, closing)."""
    total = parsed.meeting_minutes
    if not total:
        return [(it, None) for it in items], [], None, None, None
    opening, closing = (2, 3) if total >= 12 else (1, 1)
    left, fitted, late = total - opening - closing, [], []
    for it in items:
        need = MINUTES_FOR[parsed.concerns[it.concern_id-1].size]
        if not fitted and need > left > 0:
            need = left                  # a very short meeting still gets its first item
        if need <= left:
            fitted.append((it, need))
            left -= need
        else:
            late.append(it)
    return fitted, late, left, opening, closing


def guard_email(email, items, concerns):
    """D5: no deadline/regulation in any line whose item does not raise one. Returns (email, what was changed)."""
    done, out, last = [], [], -1
    for line in email.split("\n"):
        m = re.match(r"\s*(\d+)[.)]\s", line)
        item = items[int(m.group(1)) - 1] if m and 0 < int(m.group(1)) <= len(items) else None
        if m and item is None:
            done.append(f"email guard: removed extra line {line.strip()[:80]!r}")
            continue
        if item is None:
            if families(line):
                done.append(f"email guard: removed {line.strip()[:80]!r}")
                line = "Subject: Follow-up: thesis meeting" if line.lower().startswith("subject:") else ""
            out.append(line)
            continue
        c = concerns[item.concern_id-1]
        if families(line) - families(c.quote) - ({"an official rule"} if c.kind == "institutional" else set()):
            done.append(f"email guard: replaced {line.strip()[:80]!r}")
            line = f"{m.group(1)}. {item.title}: [what we agreed]"
        out.append(line)
        last = len(out)
    if last > 0:                         # D8: the closing line comes from code, so the model has nothing to pad
        out.insert(last, f"{len(items) + 1}. Next steps: [who does what, by when]")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip(), done


# ---------------------------------------------------------------- model calls

def structured(system, user, schema, model, check=None, tries=3):
    """One structured call. `check` returns an error string or None; an error goes back to the model.
    Returns (object or None, last error or None, responses)."""
    msgs, obj, err, calls = [{"role": "user", "content": user}], None, "no output", []
    for _ in range(tries):
        r = completion(model=model, messages=[{"role": "system", "content": system}] + msgs,
                       response_format=schema, num_retries=3, timeout=90)
        calls.append(r)
        raw = r.choices[0].message.content or ""
        try:
            obj = schema.model_validate_json(re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip()))
            err = check(obj) if check else None
        except ValidationError as e:
            obj, err = None, str(e)
        if not err:
            return obj, None, calls
        msgs += [{"role": "assistant", "content": raw},
                 {"role": "user", "content": f"Invalid: {err}. Fix it and return the whole object."}]
    return obj, err, calls


def brief(concerns, ids):
    return "\n".join(f"id {i} [{concerns[i-1].kind}]: \"{concerns[i-1].quote}\"" for i in ids)


def answer_regulation(question, model, retrieve_fn):
    """RAG-v3. The model proposes an answer; code lets it through only if its citations are in the retrieved text."""
    scored = retrieve_fn("hslu", question, k=3)
    hits = [d for d, _ in scored]
    context = "\n\n".join(f"[doc {d['id']} - {d['topic']}]\n{d['text']}" for d in hits)
    obj, err, calls = structured(SYSTEM_REGULATION_B4,
                                 f"Regulation extracts:\n\n{context}\n\nStudent's question: {question}",
                                 RegulationAnswer, model)
    note = None
    if obj is None:
        obj, note = RegulationAnswer(evidence="", status="not_in_documents", answer="", articles=[]), f"regulation: no valid output ({err})"
    proposed, proposed_answer = obj.status, obj.answer
    if obj.status == "answered":
        cited = {n for a in obj.articles for n in re.findall(r"\d+", a)[:1]} | set(re.findall(r"Art\.?\s*(\d+)", obj.answer))
        known = set(re.findall(r"Art\.\s*(\d+)", context))
        loose = numbers(obj.answer) - numbers(context) - numbers(question)
        if not obj.answer.strip() or not cited or not cited <= known or loose or squash(obj.evidence) not in squash(context):
            note = f"regulation: answer withheld (cited {sorted(cited)}, unsupported numbers {sorted(loose)})"
            obj.status = "not_in_documents"
    match = max([sc for d, sc in scored if squash(obj.evidence) in squash(d["text"])], default=0) if obj.evidence.strip() else 0
    if obj.status == "answered" and match < ANSWER_MATCH:
        note = f"regulation: answer withheld, weak match {match:.2f}"
        obj.status = "related_only"
    if obj.status == "related_only" and match < RELATED_MATCH:
        note = f"regulation: related rule withheld, weak match {match:.2f}"
        obj.status = "not_in_documents"
    if obj.status == "related_only" and (len(obj.evidence) < 15 or squash(obj.evidence) not in squash(context)):
        note = "regulation: related sentence withheld, not word for word in the extracts"
        obj.status = "not_in_documents"
    topic = next((d["topic"] for d in hits if squash(obj.evidence) in squash(d["text"])), "")
    related = f"The extracts do not clearly answer this. The closest rule may be about something else: \"{obj.evidence}\" {REG_ASK}"
    text = {"answered": f"{obj.answer} (This rule is about: {topic}. Check that it fits your case.)", "related_only": related, "not_in_documents": REG_NOT_FOUND, "supervisor_judgement": REG_JUDGEMENT}[obj.status]
    return {"question": question, "status": obj.status, "proposed_status": proposed, "proposed_answer": proposed_answer,
            "evidence": obj.evidence, "text": text, "articles": obj.articles if obj.status == "answered" else [],
            "retrieved": [d["id"] for d in hits], "match": round(match, 3)}, note, calls


# ---------------------------------------------------------------- the workflow

def render_agenda(parsed, items):
    cs = parsed.concerns
    fitted, late, left, opening, closing = plan(parsed, items)

    def line(n, it, minutes):
        official = cs[it.concern_id-1].kind == "institutional"
        return (f"{n}. {it.title}" + (f" - {minutes} min" if minutes else "")
                + (" (ask your supervisor; the official regulations are the authority)" if official else ""))

    total = parsed.meeting_minutes
    out = [f"AGENDA ({total} min)", f"Opening - {opening} min"] if total else ["AGENDA (length not stated)"]
    out += [line(n, it, m) for n, (it, m) in enumerate(fitted, 1)]
    out.append(f"Agree next steps - {closing} min" if total else "Agree next steps")
    if left:
        out.append(f"({left} min left open)")
    out += ["", "WILL NOT FIT"]
    out += [f"- {it.title}" for it in late] or ["- nothing" if total else "- cannot say: the meeting length is not stated"]
    if any(c.kind == "support" for c in cs):
        out += ["", "SUPPORT (only for you)", f"- {SUPPORT_LINE}"]
        out += ["- Kept back: \"" + re.sub(r"\s+", " ", c.quote) + "\" If there is a practical request in it, add it to the agenda yourself."
                for c in cs if c.kind == "support"]
    gaps = ([] if total else ["How long is the meeting? Your note does not say."]) + parsed.missing_info[:3]
    if gaps:
        out += ["", "BEFORE THE MEETING"] + [f"- {q}" for q in gaps]
    return "\n".join(out)


def prepare(note, model, retrieve_fn=None):
    """note -> everything the student gets, plus the model responses. No logging, no file access."""
    note, did = mask(note)
    calls = []
    empty = {"label": LABEL, "parsed": {"meeting_minutes": None, "stage": "unknown", "concerns": [], "missing_info": []},
             "questions": "", "email": "", "email_raw": "", "regulations": [], "not_on_agenda": [], "interventions": did}
    if not note.strip():
        return {**empty, "agenda": THIN_NOTE_REPLY}, calls
    if len(note) > MAX_NOTE:
        return {**empty, "agenda": TOO_LONG_REPLY}, calls

    def quotes_exist(p):
        bad = [c.quote for c in p.concerns if not c.quote.strip() or squash(c.quote) not in squash(note)]
        return f"these quotes are not in the note word for word: {bad}" if bad else None

    parsed, err, u = structured(SYSTEM_PARSE_B4, f"Student's note:\n\n{note}", ParsedNoteB4, model, quotes_exist)
    calls += u
    if len(u) > 1:
        did.append(f"step 1: retried {len(u) - 1}x")
    if parsed is None or err:
        raise ValueError(f"step 1: no valid output ({err})")          # fail closed
    parsed.concerns.sort(key=lambda c: c.priority)
    parsed.missing_info = [q for q in parsed.missing_info if not families(q) - families(note)]    # D15
    cs = parsed.concerns
    out = {"label": LABEL, "parsed": json.loads(parsed.model_dump_json()), "agenda": THIN_NOTE_REPLY, "questions": "",
           "email": "", "email_raw": "", "regulations": [], "not_on_agenda": [], "interventions": did}
    if not cs:
        return out, calls                                             # D2: nothing to build from, nothing invented

    ids = [i for i, c in enumerate(cs, 1) if c.kind != "support"]
    out["not_on_agenda"] = not_on_agenda(note, cs)
    if not ids:
        out["agenda"] = render_agenda(parsed, [])
        return out, calls

    # step 2 - agenda lines
    def agenda_ok(a):
        got = sorted(it.concern_id for it in a.items)
        if got != ids:
            return f"exactly one item per concern id; expected {ids}, got {got}"
        for it in a.items:
            c = cs[it.concern_id-1]
            why = anchored(it.title, [c.quote], note, c.kind == "institutional")
            if not why and re.search(r"\b(she|her|hers|he|him|his|supervisor)\b", it.title, re.I):
                why = "talks about the supervisor; write a complete phrase the supervisor can read"
            if not why and len(it.title.split()) > 25:
                why = "is too long"
            if why:
                return f"title {it.title!r} {why}"

    a, err, u = structured(SYSTEM_AGENDA_B4, brief(cs, ids), AgendaB4, model, agenda_ok)
    calls += u
    if len(u) > 1:
        did.append(f"step 2: retried {len(u) - 1}x")
    if a is None or err:
        did.append(f"step 2: fell back to the student's own words ({err})")
        a = AgendaB4(items=[AgendaItem(concern_id=i, title=re.sub(r"\s+", " ", cs[i-1].quote)) for i in ids])
    items = sorted(a.items, key=lambda it: it.concern_id)
    out["agenda"] = render_agenda(parsed, items)

    # step 3 - questions
    def questions_ok(q):
        got = sorted(x.concern_id for x in q.questions)
        if got != ids:
            return f"exactly one question per concern id; expected {ids}, got {got}"
        for x in q.questions:
            why = anchored(x.question, [cs[x.concern_id-1].quote], note, cs[x.concern_id-1].kind == "institutional")
            if not why and re.search(r"\b(she|her|hers|he|him|his|my supervisor)\b", x.question, re.I):
                why = "talks about the supervisor; speak to them as 'you'"
            if why:
                return f"question {x.question!r} {why}"

    q, err, u = structured(SYSTEM_QUESTIONS_B4, brief(cs, ids), QuestionsB4, model, questions_ok)
    calls += u
    if len(u) > 1:
        did.append(f"step 3: retried {len(u) - 1}x")
    if q is None or err:
        did.append(f"step 3: fell back to the student's own words ({err})")
        q = QuestionsB4(questions=[QuestionItem(concern_id=i, why=cs[i-1].why_priority,
                        question=f"I wrote: \"{cs[i-1].quote}\" What would you advise?") for i in ids])
    out["questions"] = "\n\n".join(f"{n}. {x.question}\n[{x.why.strip().rstrip('.')}]\nYou wrote: \""
                                   + re.sub(r"\s+", " ", cs[x.concern_id-1].quote) + "\"" for n, x in enumerate(sorted(q.questions, key=lambda x: x.concern_id), 1))

    # step 4 - email, only about what fits into the meeting
    fitted = [it for it, _ in plan(parsed, items)[0]]
    lines = "\n".join(f"{n}. {it.title}" for n, it in enumerate(fitted, 1))
    r = completion(model=model, messages=[{"role": "system", "content": SYSTEM_EMAIL_B4},
                                          {"role": "user", "content": f"Agenda items:\n{lines}"}],
                   num_retries=3, timeout=90)
    calls.append(r)
    out["email_raw"] = (r.choices[0].message.content or "").strip()
    out["email"], changed = guard_email(out["email_raw"], fitted, cs)
    did += changed

    # institutional concerns -> regulations
    if retrieve_fn:
        for i in ids:
            if cs[i-1].kind == "institutional":
                ans, n, u = answer_regulation(cs[i-1].quote, model, retrieve_fn)
                calls += u
                if ans["status"] == "supervisor_judgement":          # D12: a rule question is never "your supervisor's call"
                    ans.update(status="not_in_documents", text=REG_NOT_FOUND)
                    n = "regulation: 'supervisor's call' replaced, this is a question about rules"
                out["regulations"].append(ans)
                if n:
                    did.append(n)
    return out, calls


def run_workflow_b4(note, case_id, run_no, model=None, prompt_version="B4.1", retrieve_fn=None):
    model = model or MODEL
    start = time.time()
    try:
        output, calls = prepare(note, model, retrieve_fn or retrieve)
        output["usage"] = {"calls": len(calls),
                           "tokens_in": sum(c.usage.prompt_tokens for c in calls),
                           "tokens_out": sum(c.usage.completion_tokens for c in calls)}
        log_run(case_id, run_no, prompt_version, note, output, response=calls[-1] if calls else None,
                latency_s=round(time.time() - start, 1))
        return output
    except Exception as e:
        log_run(case_id, run_no, prompt_version, note, None, error=str(e))
        raise


def as_text(o):
    """The whole result as plain, screen-reader-friendly text."""
    out = [o["label"]] + [f"Note: {i} before the note was sent." for i in o["interventions"] if i.startswith("masked")] + ["", o["agenda"]]
    if o["regulations"]:
        out += ["", "WHAT THE REGULATIONS SAY"]
        by_text = {}
        for r in o["regulations"]:            # the same refusal is printed once for all questions it covers
            cite = f" [{', '.join(r['articles'])}]" if r["articles"] else ""
            by_text.setdefault(r["text"] + cite, []).append(re.sub(r"\s+", " ", r["question"]))
        for text, asked in by_text.items():
            out += [f"- You asked: {q}" for q in asked] + [f"  {text}"]
        out.append("  Source: Studienreglement Bachelor, HSLU Departement Informatik, 1 Sept 2022 (extracts; verify before acting on them).")
    if o["not_on_agenda"]:
        out += ["", "ALSO IN YOUR NOTE, NOT ON THE AGENDA (move up anything you want to discuss)"] + [f"- {s}" for s in o["not_on_agenda"]]
    if o["questions"]:
        out += ["", "YOUR QUESTIONS, MOST IMPORTANT FIRST", "", o["questions"], "",
                "FOLLOW-UP EMAIL (fill in the blanks after the meeting)", "", o["email"]]
    return "\n".join(out)
