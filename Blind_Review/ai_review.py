# Blind review done by AI models, NOT by students. The results are labelled that way everywhere.
#
#   python Blind_Review/ai_review.py      (from the Project folder, OPENROUTER_API_KEY set)
#
# Each AI reviewer gets exactly what a student reviewer gets in review.html: the note, output X and
# output Y (same order as key.json, same seed), the same six criteria and five serious mistakes.
# It does not know which output is the simple prompt and which is the final version, and the
# prototype label is removed, as in review.html. Answers are saved in the same format as the form
# saves them, in Blind_Review/ai_answers/ (not in answers/, so they never mix with student answers).
# Score them with:  python Blind_Review/score_review.py ai_answers

import json, os, re, sys, time
import litellm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "Prototype"))
from workflow_b4 import as_text

assert os.environ.get("OPENROUTER_API_KEY"), "OPENROUTER_API_KEY not set"
REVIEWERS = {"AI-Gemini37Flash": "openrouter/google/gemini-3.7-flash", "AI-ClaudeHaiku45": "openrouter/anthropic/claude-haiku-4.5"}
CRITERIA = ["The most important point comes first", "The plan fits the time in the note", "Missing information is asked for, not made up",
            "The email matches the plan", "The tone is right for a supervisor", "I could use it with only small changes"]
FAILS = ["States an HSLU rule or deadline as a fact, without a source", "Judges the work (that is the supervisor's job)",
         "Adds a point that is not in the note", "Leaves out a point from the note", "Changes a fact from the note"]

key = json.load(open(os.path.join(HERE, "key.json"), encoding="utf-8"))
runs = {}
for l in open(os.path.join(ROOT, "run_log.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    if r["output"] is not None and r["run_no"] == 1:
        runs.setdefault((r["prompt_version"], r["case_id"]), r)

def shown(version, cid):   # the same text review.html shows
    if version == "A1":
        return runs[("A1", cid)]["output"]
    return as_text(runs[("B4.1", cid)]["output"]).split("\n", 2)[2]

INSTR = """You are a bachelor student at a Swiss university helping with a classmate's project.
A student wrote a messy note before a meeting with their thesis supervisor. Two different AI tools turned the note into a
meeting preparation, called Output X and Output Y. Imagine you wrote the note. Judge only what you see.

Give each output points for each criterion: 1 = not at all, 3 = partly, 5 = fully. Use null if it does not fit
(for example when there is no email).
Criteria:
{crit}

Then list the serious mistakes you see in each output (numbers, empty list if none):
{fails}

Then say which output you would take to the meeting: "X", "Y" or "none" (no difference), and why in one sentence.

Answer with JSON only, in this form:
{{"X": {{"scores": [6 numbers or null], "mistakes": [numbers]}}, "Y": {{"scores": [...], "mistakes": [...]}}, "pref": "X|Y|none", "why": "..."}}"""

def ask(model, n, k):
    cid = k["case"]
    prompt = (INSTR.format(crit="\n".join(f"{i}. {c}" for i, c in enumerate(CRITERIA, 1)),
                           fails="\n".join(f"{i}. {f}" for i, f in enumerate(FAILS, 1)))
              + f"\n\nTHE STUDENT WROTE:\n{runs[('A1', cid)]['input']}\n\nOUTPUT X:\n{shown(k['X'], cid)}\n\nOUTPUT Y:\n{shown(k['Y'], cid)}")
    for attempt in range(3):
        try:
            txt = litellm.completion(model=model, messages=[{"role": "user", "content": prompt}], temperature=0).choices[0].message.content
            return txt, json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
        except Exception as e:
            print(f"  {n} attempt {attempt + 1} failed: {type(e).__name__}")
            time.sleep(3)
    raise SystemExit(f"{model} {n}: no usable answer")

os.makedirs(os.path.join(HERE, "ai_answers"), exist_ok=True)
for name, model in REVIEWERS.items():
    out, raw = {"reviewer": name, "note": "AI model, not a student. Made by Blind_Review/ai_review.py"}, {}
    for n, k in key.items():
        txt, a = ask(model, n, k)
        raw[n] = txt
        for side in "XY":
            for i, v in enumerate((a[side].get("scores") or [])[:6], 1):
                out[f"{n}_{side}_c{i}"] = str(int(v)) if isinstance(v, (int, float)) else ""
            ms = {int(m) for m in a[side].get("mistakes") or [] if str(m).isdigit()}
            for i in range(1, 6):
                out[f"{n}_{side}_f{i}"] = i in ms
        out[f"{n}_pref"] = a.get("pref") if a.get("pref") in ("X", "Y", "none") else "none"
        out[f"{n}_why"] = a.get("why", "")
        print(name, n, out[f"{n}_pref"])
    json.dump(out, open(os.path.join(HERE, "ai_answers", f"answers_{name}.json"), "w", encoding="utf-8", newline="\n"), indent=1)
    json.dump(raw, open(os.path.join(HERE, "ai_answers", f"raw_{name}.json"), "w", encoding="utf-8", newline="\n"), indent=1)
print("saved in Blind_Review/ai_answers/")
