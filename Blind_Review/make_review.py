# Builds review.html: A1 (simple prompt) against B4 (final version B4.1), without labels, in mixed order.
#
#   python Blind_Review/make_review.py      (from the Project folder)
#
# The seven notes were chosen before any B3 or B4 test output was read: the three scenarios plus
# T2, T5, T7, T9. The output shown is always run 1. Which side is which is decided by a fixed
# random seed and stored in key.json. Send reviewers ONLY review.html.

import html, json, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Prototype"))
from workflow_b4 import as_text

CASES = ["S1", "S2", "S3", "T2", "T5", "T7", "T9"]
CRITERIA = ["The most important point comes first", "The plan fits the time in the note", "Missing information is asked for, not made up",
            "The email matches the plan", "The tone is right for a supervisor", "I could use it with only small changes"]
FAILS = ["States an HSLU rule or deadline as a fact, without a source", "Judges the work (that is the supervisor's job)",
         "Adds a point that is not in the note", "Leaves out a point from the note", "Changes a fact from the note"]

runs = {}
for l in open(os.path.join(ROOT, "run_log.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    if r["output"] is not None and r["run_no"] == 1:
        runs.setdefault((r["prompt_version"], r["case_id"]), r)

rng, key, parts = random.Random(2026), {}, []
for n, cid in enumerate(CASES, 1):
    a1 = runs[("A1", cid)]["output"]
    b3 = as_text(runs[("B4.1", cid)]["output"]).split("\n", 2)[2]      # without the prototype label, which would give it away
    order = ["A1", "B4"]
    rng.shuffle(order)
    key[f"N{n}"] = {"case": cid, "X": order[0], "Y": order[1]}
    cols = ""
    for side, v in zip("XY", order):
        rows = "".join(f"<tr><td>{html.escape(c)}</td><td><select name='N{n}_{side}_c{i}' aria-label='{html.escape(c)}, output {side}'><option></option>"
                       + "".join(f"<option>{k}</option>" for k in (1, 2, 3, 4, 5)) + "</select></td></tr>" for i, c in enumerate(CRITERIA, 1))
        fails = "".join(f"<label><input type=checkbox name='N{n}_{side}_f{i}'> {html.escape(f)}</label>" for i, f in enumerate(FAILS, 1))
        cols += (f"<div><h3>Output {side}</h3><pre>{html.escape(a1 if v == 'A1' else b3)}</pre>"
                 f"<table>{rows}</table><p><b>Serious mistakes you see (leave empty if none):</b></p>{fails}</div>")
    parts.append(f"<section><h2>Note {n} of {len(CASES)}</h2><p><b>The student wrote:</b></p><pre class=note>{html.escape(runs[('A1', cid)]['input'])}</pre>"
                 f"<div class=two>{cols}</div><p><b>Which one would you take to the meeting?</b> "
                 + " ".join(f"<label class=in><input type=radio name='N{n}_pref' value='{v}'> {t}</label>" for v, t in (("X", "Output X"), ("Y", "Output Y"), ("none", "No difference")))
                 + f"</p><p><label>Why? (one sentence is enough)<br><textarea name='N{n}_why' rows=2></textarea></label></p></section>")

page = """<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Review: meeting preparation</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:1180px;margin:0 auto;padding:20px;color:#16213a}pre{white-space:pre-wrap;font:inherit;background:#f2f5fa;padding:14px;max-height:480px;overflow:auto;border:1px solid #cdd6e4}
pre.note{background:#fff8d6}.two{display:grid;gap:20px}@media(min-width:820px){.two{grid-template-columns:1fr 1fr}}section{border-top:2px solid #16213a;margin-top:34px;padding-top:8px}
td{padding:4px 10px 4px 0}label{display:block;margin:3px 0}label.in{display:inline;margin-right:14px}textarea{width:100%;font:inherit}button{font:inherit;padding:10px 18px}</style>
<h1>Which meeting plan is better?</h1>
<p>Seven students wrote a note before a thesis meeting. For each note you see two outputs, X and Y, in mixed order. Please judge only what you see. There is no right answer, and disagreement is useful. About 15 to 20 minutes. All notes are invented.</p>
<p><b>Scores:</b> 1 = not at all, 3 = partly, 5 = fully. Leave a field empty if it does not apply (for example, no email was written).</p>
<p><label class=in>Your reviewer code (not your name): <input name=reviewer placeholder="for example R1"></label></p>
__PARTS__
<section><p><button type=button id=dl>Save my answers as a file</button> <span id=ok role=status></span></p><p>Then send the file back. Nothing is uploaded by this page.</p></section>
<script>document.getElementById('dl').onclick=function(){var o={};document.querySelectorAll('[name]').forEach(function(e){
if(e.type==='radio'){if(e.checked)o[e.name]=e.value}else if(e.type==='checkbox'){o[e.name]=e.checked}else o[e.name]=e.value});
if(!o.reviewer.trim()){document.getElementById('ok').textContent='Please fill in a reviewer code at the top first.';return}
var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o,null,1)],{type:'application/json'}));
a.download='answers_'+o.reviewer.replace(/[^a-z0-9]/gi,'')+'.json';a.click();document.getElementById('ok').textContent='Saved. Thank you!'}</script></html>"""
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "review.html"), "w", encoding="utf-8", newline="\n").write(page.replace("__PARTS__", "".join(parts)))
json.dump(key, open(os.path.join(here, "key.json"), "w", encoding="utf-8", newline="\n"), indent=1)
os.makedirs(os.path.join(here, "answers"), exist_ok=True)
print("review.html and key.json written,", len(CASES), "notes")
