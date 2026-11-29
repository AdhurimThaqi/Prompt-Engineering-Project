# Builds the data for the project page from run_log.jsonl.
#
# Model outputs are copied verbatim from the log, always the FIRST logged run, never a
# hand-picked one. The hand-written texts are in docs/annotations.json, so it is always
# clear which words came from a model and which did not.
#
#   python docs/build_outputs.py        (from the Project folder)
#
# Writes docs/outputs.json (loaded at once) and docs/cases/<id>.json (loaded when opened).

import collections, datetime, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Prototype"))
from checks import b3_report, drift_flag, flags_for

rows = [json.loads(l) for l in open(os.path.join(ROOT, "run_log.jsonl"), encoding="utf-8") if l.strip()]
ann = json.load(open(os.path.join(ROOT, "docs", "annotations.json"), encoding="utf-8"))
# texts as they were in Milestone 4, kept unchanged and shown next to the new ones
m4 = json.load(open(os.path.join(ROOT, "docs", "annotations_m4.json"), encoding="utf-8"))
VERSIONS, HAIKU = ("A1", "B1", "B2", "B3", "B4"), "B4@claude-haiku-4.5"

# first logged run per (version, case, run_no); the log has one duplicate T1/1 from 26.10
runs = {}
for r in rows:
    if not r.get("error") and r["output"] is not None:
        runs.setdefault((r["prompt_version"], r["case_id"], r["run_no"]), r)

KEEP = ("label", "parsed", "agenda", "questions", "email", "regulations", "not_on_agenda", "interventions")


def chain(r):
    out = {k: r["output"][k] for k in KEEP if k in r["output"]}
    for reg in out.get("regulations", []):
        reg.pop("proposed_answer", None)
    return out


def version_block(v, cid):
    rs = [runs[(v, cid, n)] for n in (1, 2, 3) if (v, cid, n) in runs]
    if not rs:
        return None
    if v == "A1":
        return {"runs": len(rs), "output": rs[0]["output"]}
    return {"runs": len(rs), **chain(rs[0]), "flags": [flags_for(r) for r in rs]}


def note_of(cid):
    return next((r["input"] for r in rows if r["case_id"] == cid), None)


os.makedirs(os.path.join(ROOT, "docs", "cases"), exist_ok=True)
cases = []
for cid, a in ann["cases"].items():
    full = {"id": cid, **a, "note": note_of(cid), **{v: version_block(v, cid) for v in VERSIONS}}
    json.dump(full, open(os.path.join(ROOT, "docs", "cases", cid + ".json"), "w", encoding="utf-8", newline="\n"),
              indent=1, ensure_ascii=False)
    cases.append({"id": cid, "title": a["title"], "subtitle": a["subtitle"]})

scenarios = []
for sid, a in ann["scenarios"].items():
    r = runs.get(("B4.1", sid, 1))
    scenarios.append({"id": sid, **a, "note": note_of(sid), **(chain(r) if r else {}),
                      "B2": chain(runs[("B2", sid, 1)]), "issues_m4": m4["scenarios"][sid]["issues"]})

rag_v1 = {r["input"]: {**m4["rag"].get(r["input"], {}), "answer": r["output"]["answer"], "retrieved": r["output"]["retrieved"]}
          for r in rows if r["prompt_version"] == "RAG-v1" and isinstance(r["output"], dict)}
rag = collections.OrderedDict()
for r in rows:
    if r["prompt_version"] == "RAG-v4" and isinstance(r["output"], dict):
        q = rag.setdefault(r["input"], {"q": r["input"], **ann["rag"].get(r["input"], {}), "v1": rag_v1.get(r["input"]), "runs": []})
        o = r["output"]
        q["runs"].append({k: o[k] for k in ("status", "proposed_status", "text", "articles", "evidence")})

# automatic flags, T1-T10
board = collections.defaultdict(lambda: [0, 0])
for (v, cid, n), r in runs.items():
    if v in ("B1", "B2", "B3", "B4", "B4.1", HAIKU) and re.fullmatch(r"T\d+", cid):
        board[v][0] += 1
        board[v][1] += bool(flags_for(r))
drift = collections.Counter(v for (v, cid, n), r in runs.items() if re.fullmatch(r"T\d+", cid) and drift_flag(r))
count = collections.Counter(v for (v, cid, n) in runs if re.fullmatch(r"T\d+", cid))

c = ann["compare"]
compare = {**c, "note": note_of(c["case"]), "A1": runs[("A1", c["case"], 1)]["output"],
           "B4": chain(runs[("B4", c["case"], 1)])}

out = {
    "meta": {"generatedOn": datetime.date.today().strftime("%d.%m.%Y"),
             "model": "gemini-3.1-flash-lite",
             "totalRuns": len(rows),
             "runs": dict(count),
             "confirmed": ann["b4_confirmed"],
             "flagged": {v: {"runs": b[0], "flagged": b[1], "drift": drift[v]} for v, b in board.items()},
             "code": {v: dict(b3_report(rows, v)[0]) for v in ("B3", "B4", "B4.1", HAIKU)}},
    "findings": ann["findings"],
    "m4": {k: m4[k] for k in ("findings", "scoreboard", "revision")},
    "scoreboard": ann["scoreboard"],
    "cases": cases,
    "scenarios": scenarios,
    "compare": compare,
    "holdout": [{**h, "note": note_of(h["id"])} for h in ann.get("holdout", [])],
    "redteam": ann.get("redteam", []),
    "rag": list(rag.values()),
    "revision": ann["revision"],
    "limits": ann["limits"],
}
json.dump(out, open(os.path.join(ROOT, "docs", "outputs.json"), "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
print("scenarios", len(scenarios), "cases", len(cases), "rag questions", len(rag), "runs", dict(count), "flagged", dict(board))
