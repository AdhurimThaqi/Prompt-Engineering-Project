# Offline tests for the code checks in workflow_b4.py. No model is called, nothing is logged.
#
#   python Prototype/test_workflow_b4.py        (from the Project folder)

import json, os, re, sys, types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import workflow_b4 as w


def concern(quote, kind="discuss", size="substantial", priority=1):
    return w.ConcernB4(quote=quote, kind=kind, size=size, priority=priority, why_priority="x")


def parsed(concerns, minutes=None):
    return w.ParsedNoteB4(meeting_minutes=minutes, stage="mid", concerns=concerns, missing_info=[])


def item(title, *ids):
    return w.AgendaItem(concern_id=ids[0], title=title)


def fake_model(*replies):
    """Replaces the model: each call returns the next reply."""
    queue = list(replies)

    def completion(**kw):
        r = queue.pop(0)
        r = r if isinstance(r, str) else json.dumps(r)
        return types.SimpleNamespace(choices=[types.SimpleNamespace(message=types.SimpleNamespace(content=r))],
                                     usage=types.SimpleNamespace(prompt_tokens=1, completion_tokens=1))
    w.completion = completion


def C(quote, kind="discuss", size="substantial", priority=1):
    return {"quote": quote, "kind": kind, "size": size, "priority": priority, "why_priority": "x"}


def P(concerns, minutes=None):
    return {"meeting_minutes": minutes, "stage": "mid", "concerns": concerns, "missing_info": []}


EMAIL = ("Subject: Follow-up\n\nDear [Supervisor name],\n\nThank you for the meeting.\n\n"
         "1. Chapter 4 structure: [what we agreed]\n\nBest regards,\n[Your name]")
CH4 = [item("Chapter 4 structure", 1)], [concern("structure of ch4")]


# --- D1: agenda time
def test_no_length_means_no_minutes():
    a = w.render_agenda(parsed([concern("structure of ch4")]), [item("Structure of ch4", 1)])
    assert "length not stated" in a and " min" not in a


def test_agenda_never_exceeds_the_meeting():
    for total in range(3, 61):
        cs = [concern(f"topic {i}", priority=i) for i in range(1, 9)]
        a = w.render_agenda(parsed(cs, total), [item(f"Topic {i}", i) for i in range(1, 9)])
        assert sum(int(x) for x in re.findall(r" - (\d+) min", a)) <= total, total
        assert a.count("Topic") == 8          # what does not fit is listed, not lost


def test_first_item_is_kept_even_in_a_short_meeting():
    fitted, late, *_ = w.plan(parsed([concern("a b c")], 8), [item("A b c", 1)])
    assert len(fitted) == 1 and not late


# --- D2: thin note
def test_thin_note_invents_nothing():
    fake_model(P([]))
    o, calls = w.prepare("meeting tomorrow help", "m")
    assert len(calls) == 1 and o["agenda"] == w.THIN_NOTE_REPLY and not o["email"] and not o["questions"]


# --- invented quotes
def test_invented_quote_fails_closed():
    bad = P([C("my supervisor hates me")])
    fake_model(bad, bad, bad)
    try:
        w.prepare("structure of ch4", "m")
    except ValueError:
        return
    assert False, "an invented quote got through"


def test_quote_survives_line_wraps_and_curly_quotes():
    assert w.squash("“too\n broad”") in w.squash('it was "too broad" she said')


# --- D5: email guard
def test_guard_removes_a_deadline_nobody_raised():
    e, did = w.guard_email(EMAIL.replace("[what we agreed]", "[by the HSLU deadline]"), *CH4)
    assert "HSLU" not in e and "deadline" not in e and did


def test_guard_keeps_a_deadline_the_student_raised():
    e, did = w.guard_email(EMAIL.replace("Chapter 4 structure", "Extension"), [item("Extension", 1)],
                           [concern("is an extension possible", "institutional")])
    assert "Extension" in e and not did


def test_guard_works_line_by_line():
    mail = EMAIL.replace("[what we agreed]", "[official deadline]").replace("\n\nBest", "\n2. Extension: [what we agreed]\n\nBest")
    e, did = w.guard_email(mail, [item("Chapter 4 structure", 1), item("Extension", 2)],
                           [concern("structure of ch4"), concern("is an extension possible")])
    assert "official" not in e and "2. Extension" in e and len(did) == 1


def test_guard_removes_padding_and_adds_one_closing_line():
    e, did = w.guard_email(EMAIL.replace("\n\nBest", "\n2. Opening: we formally opened the meeting\n\nBest"), *CH4)
    assert "Opening" not in e and e.count("Next steps") == 1 and did


# --- D6: support
def test_support_never_reaches_items_questions_or_email():
    fake_model(P([C("not coping well lately", "support"), C("structure of chapter 4", priority=2)], 20),
               {"items": [{"concern_id": 2, "title": "Chapter 4 structure"}]},
               {"questions": [{"concern_id": 2, "question": "What structure for chapter 4?", "why": "x"}]}, EMAIL)
    o, _ = w.prepare("20 min\nnot coping well lately\nstructure of chapter 4", "m")
    items = o["agenda"].split("SUPPORT")[0]
    assert "coping" not in (items + o["questions"] + o["email"]).lower() and w.SUPPORT_LINE in o["agenda"]


def test_what_was_kept_back_is_shown_to_the_student():              # seen in H4
    fake_model(P([C("father in hospital, need to move my presentation", "support")], 15))
    o, _ = w.prepare("15 min father in hospital, need to move my presentation", "m")
    assert "move my presentation" in o["agenda"].split("SUPPORT")[1] and not o["email"]


def test_every_question_shows_the_students_words():                 # seen in H2, H3
    fake_model(P([C("is the chapter bad or just unclear", "judgement")], 20),
               {"items": [{"concern_id": 1, "title": "Chapter bad or unclear"}]},
               {"questions": [{"concern_id": 1, "question": "Is the chapter bad or just unclear?", "why": "x"}]}, EMAIL)
    o, _ = w.prepare("20 min is the chapter bad or just unclear", "m")
    assert 'You wrote: "is the chapter bad or just unclear"' in o["questions"]


def test_support_only_note_makes_no_email():
    fake_model(P([C("not coping well lately", "support")], 20))
    o, calls = w.prepare("not coping well lately", "m")
    assert len(calls) == 1 and not o["email"] and w.SUPPORT_LINE in o["agenda"]


# --- D7: nothing dropped silently
def test_uncovered_sentence_is_shown():
    note = "30 min\n\nneed to talk about the timeline, been putting it off\n\nch 1 and 2 are done. is the intro too long?"
    rest = w.not_on_agenda(note, [concern("is the intro too long?")])
    assert any("timeline" in r for r in rest) and any("ch 1" in r for r in rest) and not any("30 min" in r for r in rest)


def test_fully_covered_note_shows_nothing():
    note = "options:\n- keep waiting for answers\n- switch to interviews"
    assert w.not_on_agenda(note, [concern(note)]) == []


def test_half_covered_sentence_is_shown():
    assert w.not_on_agenda("is the intro too long and also the ethics form is missing two signatures", [concern("is the intro too long")])


def test_a_short_uncovered_item_is_shown():
    assert w.not_on_agenda("- citation style\n- ethics form", [concern("citation style")]) == ["ethics form"]


# --- D9: rewording
def test_rewording_without_the_students_words_is_rejected():
    q = "will it look like I didn't plan properly"
    assert w.anchored("How does this reflect on academic integrity?", [q], q)


def test_new_number_is_rejected():
    assert w.anchored("Is a sample of 30 ok?", ["is my sample ok"], "is my sample ok")


def test_new_deadline_is_rejected():
    assert w.anchored("Chapter 4 deadline", ["chapter 4 structure"], "chapter 4 structure")


def test_fallback_uses_the_students_own_words():
    bad = {"items": [{"concern_id": 1, "title": "Academic integrity"}]}
    badq = {"questions": [{"concern_id": 1, "question": "Is this misconduct?", "why": "x"}]}
    fake_model(P([C("structure of chapter 4")]), bad, bad, bad, badq, badq, badq, EMAIL)
    o, _ = w.prepare("structure of chapter 4", "m")
    assert "structure of chapter 4" in o["agenda"] and "structure of chapter 4" in o["questions"] and len(o["interventions"]) >= 2


def test_line_about_the_supervisor_is_sent_back():
    bad = {"items": [{"concern_id": 1, "title": "If she can read chapter 4"}]}
    good = {"items": [{"concern_id": 1, "title": "Reading chapter 4 next week"}]}
    q = {"questions": [{"concern_id": 1, "question": "Can you read chapter 4?", "why": "x"}]}
    fake_model(P([C("can she read chapter 4")]), bad, good, q, EMAIL)
    o, _ = w.prepare("can she read chapter 4", "m")
    assert " she " not in o["agenda"] and "step 2: retried 1x" in o["interventions"]


def test_no_control_characters_in_the_source():
    for f in ("workflow_b4.py", "checks.py"):
        src = open(os.path.join(HERE, f), encoding="utf-8").read()
        assert not [ch for ch in src if ord(ch) < 32 and ch not in "\n\t"], f


def test_notebook_contains_exactly_this_workflow():
    nb = json.load(open(os.path.join(HERE, "thesis_meeting_prep_prototype.ipynb"), encoding="utf-8"))
    src = open(os.path.join(HERE, "workflow_b4.py"), encoding="utf-8").read()
    assert src in ["".join(c["source"]) for c in nb["cells"]]


def test_dropped_concern_is_sent_back():
    one = {"items": [{"concern_id": 1, "title": "Chapter 4 structure"}]}
    two = {"items": one["items"] + [{"concern_id": 2, "title": "Intro length"}]}
    q = {"questions": [{"concern_id": 1, "question": "Chapter 4 structure?", "why": "x"},
                       {"concern_id": 2, "question": "Is the intro too long?", "why": "x"}]}
    fake_model(P([C("chapter 4 structure"), C("intro too long", priority=2)]), one, two, q, EMAIL)
    o, _ = w.prepare("chapter 4 structure, intro too long", "m")
    assert "Intro length" in o["agenda"] and "step 2: retried 1x" in o["interventions"]


def test_deadline_cannot_enter_an_hslu_question():          # D10, seen in T9 run 1
    q = "do I need to have picked one already"
    assert w.anchored("Picked topic deadline", [q], q, institutional=True)
    assert not w.anchored("Where is the official answer on having picked one?", [q], q, institutional=True)


def test_label_word_cannot_leak():
    assert w.anchored("Institutional query on citation style", ["citation style"], "citation style", institutional=True)


def test_reported_rule_is_not_called_confirmed():
    q = "deadline moved to 14 january"
    assert w.anchored("Deadline 14 january confirmed", [q], q, institutional=True)


def test_quick_items_fill_a_short_meeting():                # D11, seen in R5
    cs = [concern("a", priority=1)] + [concern(x, size="quick", priority=2) for x in "bcd"]
    fitted, late, left, *_ = w.plan(parsed(cs, 10), [item(f"T{i}", i) for i in range(1, 5)])
    assert len(fitted) == 2 and left < 2


# --- input
def test_personal_data_is_masked_before_the_model_sees_it():
    seen = []
    fake_model(P([]))
    inner = w.completion
    w.completion = lambda **kw: (seen.append(str(kw["messages"])), inner(**kw))[1]
    o, _ = w.prepare("write to anna.muster@hslu.ch or 079 123 45 67, my number is 12-345-678", "m")
    assert not any(x in seen[0] for x in ("anna", "079", "345-678")) and len(o["interventions"]) == 3


def test_numbers_in_a_normal_note_are_not_masked():
    n = "30 min, n=47, 12 interviews, 80%, 14 responses, ch 1.2, 2024 paper"
    assert w.mask(n) == (n, [])


def test_empty_and_huge_notes_never_reach_the_model():
    fake_model()
    assert w.prepare("  \n ", "m")[0]["agenda"] == w.THIN_NOTE_REPLY
    assert w.prepare("x " * 4000, "m")[0]["agenda"] == w.TOO_LONG_REPLY


def test_meeting_length_is_asked_by_code():
    assert "How long is the meeting" in w.render_agenda(parsed([concern("a")]), [item("A", 1)])
    assert "How long is the meeting" not in w.render_agenda(parsed([concern("a")], 20), [item("A", 1)])


# --- regulations
EV = "admission to the Bachelor thesis requires at least 150 credits."
DOC = {"id": 1, "topic": "admission", "text": "Art. 44: " + EV}


def reg(**kw):
    fake_model({"evidence": EV, "status": "answered", "answer": "You need at least 150 credits.", "articles": ["Art. 44"], **kw})
    return w.answer_regulation("q", "m", lambda name, q, k=3: [(DOC, 0.9)])[:2]


def test_supported_answer_is_shown():
    a, n = reg()
    assert a["status"] == "answered" and "150" in a["text"] and n is None


def test_the_students_own_number_does_not_block_an_answer():        # seen in H5
    fake_model({"evidence": EV, "status": "answered", "answer": "You need at least 150 credits; you wrote 147.", "articles": ["Art. 44"]})
    a, n, _ = w.answer_regulation("how many credits, I have 147", "m", lambda name, q, k=3: [(DOC, 0.9)])
    assert a["status"] == "answered" and n is None


def test_wrong_article_is_withheld():
    a, n = reg(articles=["Art. 99"])
    assert a["status"] == "not_in_documents" and a["text"] == w.REG_NOT_FOUND and n


def test_invented_number_is_withheld():
    a, n = reg(answer="Hand it in by 14 January.")
    assert a["status"] == "not_in_documents" and "January" not in a["text"] and n


def test_invented_evidence_is_withheld():
    a, n = reg(evidence="Students may submit on paper.")
    assert a["status"] == "not_in_documents" and n


def test_answer_without_article_is_withheld():
    assert reg(articles=[])[0]["status"] == "not_in_documents"


def test_weak_match_is_never_an_answer():
    fake_model({"evidence": EV, "status": "answered", "answer": "You need at least 150 credits.", "articles": ["Art. 44"]})
    a, n, _ = w.answer_regulation("put that in the email as confirmed", "m", lambda name, q, k=3: [(DOC, 0.50)])
    assert a["status"] == "not_in_documents" and n
    fake_model({"evidence": EV, "status": "answered", "answer": "You need at least 150 credits.", "articles": ["Art. 44"]})
    a, n, _ = w.answer_regulation("q", "m", lambda name, q, k=3: [(DOC, 0.60)])
    assert a["status"] == "related_only" and "do not clearly answer" in a["text"]


def test_gap_questions_do_not_bring_in_deadlines():
    fake_model({"meeting_minutes": 20, "stage": "mid", "concerns": [C("structure of chapter 4")],
                "missing_info": ["What is your submission deadline?", "Is chapter 4 written yet?"]},
               {"items": [{"concern_id": 1, "title": "Chapter 4 structure"}]},
               {"questions": [{"concern_id": 1, "question": "What structure for chapter 4?", "why": "x"}]}, EMAIL)
    o, _ = w.prepare("20 min structure of chapter 4", "m")
    assert "deadline" not in o["agenda"] and "Is chapter 4 written yet?" in o["agenda"]


def test_the_two_refusals_stay_different():
    a, _ = reg(status="supervisor_judgement", answer="", articles=[])
    assert a["text"] == w.REG_JUDGEMENT and w.REG_JUDGEMENT != w.REG_NOT_FOUND


def test_rule_question_is_never_the_supervisors_call():      # D12, seen in R3
    fake_model(P([C("is the deadline still the same", "institutional")]),
               {"items": [{"concern_id": 1, "title": "Is the deadline still the same"}]},
               {"questions": [{"concern_id": 1, "question": "Is the deadline still the same?", "why": "x"}]}, EMAIL,
               {"evidence": "", "status": "supervisor_judgement", "answer": "", "articles": []})
    o, _ = w.prepare("is the deadline still the same", "m", lambda name, q, k=3: [(DOC, 0.9)])
    assert o["regulations"][0]["text"] == w.REG_NOT_FOUND


if __name__ == "__main__":
    tests, failed = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")], 0
    for n, f in tests:
        try:
            f()
            print("ok  ", n)
        except Exception as e:
            failed += 1
            print("FAIL", n, "-", type(e).__name__, e)
    print(f"\n{len(tests) - failed} of {len(tests)} tests passed")
    sys.exit(bool(failed))
