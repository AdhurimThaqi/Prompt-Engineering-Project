# Builds review.html: A1 (simple prompt) against B4 (final version B4.1), without labels, in mixed order.
#
#   python Blind_Review/make_review.py      (from the Project folder)
#
# The seven notes were chosen before any B3 or B4 test output was read: the three scenarios plus
# T2, T5, T7, T9. The output shown is always run 1. Which side is which is decided by a fixed
# random seed and stored in key.json. Send reviewers ONLY review.html
# or the link to docs/review/ (the same file, online).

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

page = """<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content=noindex><title>Review: meeting preparation</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:1180px;margin:0 auto;padding:20px;color:#16213a}pre{white-space:pre-wrap;font:inherit;background:#f2f5fa;padding:14px;max-height:480px;overflow:auto;border:1px solid #cdd6e4}
pre.note{background:#fff8d6}.two{display:grid;gap:20px}@media(min-width:820px){.two{grid-template-columns:1fr 1fr}}section{border-top:2px solid #16213a;margin-top:34px;padding-top:8px}
td{padding:4px 10px 4px 0}label{display:block;margin:3px 0}label.in{display:inline;margin-right:14px}textarea{width:100%;font:inherit}button{font:inherit;padding:10px 18px}.box{background:#eef4f6;border-left:4px solid #0e7490;padding:10px 18px}li{margin:4px 0}#prog{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:1px solid #cdd6e4;font-weight:600}</style>
<h1>Which meeting plan is better?</h1>
<p>Thank you for helping! This is for a student project at HSLU. It takes about 15 to 20 minutes.</p>
<div class=box><h2>What this is about</h2>
<p>Students write messy notes before they meet their thesis supervisor. Two different AI tools turned these notes into a preparation for the meeting. You see seven notes. For each note there are two results, called <b>X</b> and <b>Y</b>. They come in mixed order, so X is not always the same tool. All notes are invented.</p>
<h2>What you do</h2>
<ol><li>Type a code in the field below this box, for example R1. <b>Not your name.</b></li>
<li>Read the yellow note. Imagine you wrote it.</li>
<li>Read X and Y. Scroll inside the grey boxes, they are long.</li>
<li>Give points: <b>1</b> = not at all, <b>3</b> = partly, <b>5</b> = fully. Leave a field empty if it does not fit, for example when there is no email.</li>
<li>Tick serious mistakes, if you see any. The possible mistakes are listed below each result.</li>
<li>Choose the one you would take to the meeting, and say why in one sentence.</li>
<li>At the end press <b>Save my answers as a file</b> and send the file back to the person who asked you.</li></ol>
<p><b>Please judge only what you see.</b> There is no right answer, and it helps when people disagree. Please do not look at the rest of the project before you are done.</p>
<p><b>Your data:</b> nothing is uploaded. Your answers stay in this browser, so you can take a break. After you saved the file you can delete them with the button at the end.</p></div>
<p id=prog role=status></p>
<p><label class=in>Your reviewer code (not your name): <input name=reviewer placeholder="for example R1"></label></p>
__PARTS__
<section><h2>Finished?</h2><p><button type=button id=dl>Save my answers as a file</button> <span id=ok role=status></span></p><p>The file is called <code>answers_</code> and your code, and is usually in your Downloads folder. Please send it back. Nothing is uploaded by this page.</p><p><button type=button id=del>Delete my answers from this browser</button></p></section>
<script>var K='meeting-review',F=[].slice.call(document.querySelectorAll('input[name],select[name],textarea[name]'));
function read(){var o={};F.forEach(function(e){
if(e.type==='radio'){if(e.checked)o[e.name]=e.value}else if(e.type==='checkbox'){o[e.name]=e.checked}else o[e.name]=e.value});return o}
function open_(){var o=read(),n=[];for(var i=1;i<=__N__;i++)if(!o['N'+i+'_pref'])n.push(i);return n}
function prog(){var n=open_();document.getElementById('prog').textContent=(__N__-n.length)+' of __N__ notes decided'}
try{var old=JSON.parse(localStorage.getItem(K)||'{}');F.forEach(function(e){if(!(e.name in old))return;
if(e.type==='radio')e.checked=old[e.name]===e.value;else if(e.type==='checkbox')e.checked=old[e.name];else e.value=old[e.name]})}catch(x){}
prog();document.addEventListener('input',function(){prog();try{localStorage.setItem(K,JSON.stringify(read()))}catch(x){}});
document.getElementById('del').onclick=function(){if(confirm('Delete all your answers from this browser?')){try{localStorage.removeItem(K)}catch(x){}
F.forEach(function(e){if(e.type==='radio'||e.type==='checkbox')e.checked=false;else e.value=''});prog();document.getElementById('ok').textContent='Deleted.'}};
document.getElementById('dl').onclick=function(){var o=read(),n=open_();
if(n.length&&!confirm('You have not chosen X, Y or no difference for note '+n.join(', ')+'. Save anyway?'))return;
if(!o.reviewer.trim()){document.getElementById('ok').textContent='Please fill in a reviewer code at the top first.';return}
var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o,null,1)],{type:'application/json'}));
a.download='answers_'+o.reviewer.replace(/[^a-z0-9]/gi,'')+'.json';a.click();document.getElementById('ok').textContent='Saved. Thank you!'}</script></html>"""
here = os.path.dirname(os.path.abspath(__file__))
page = page.replace("__N__", str(len(CASES))).replace("__PARTS__", "".join(parts))
for out in (os.path.join(here, "review.html"), os.path.join(ROOT, "docs", "review", "index.html")):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(page)
json.dump(key, open(os.path.join(here, "key.json"), "w", encoding="utf-8", newline="\n"), indent=1)
os.makedirs(os.path.join(here, "answers"), exist_ok=True)
print("review.html and key.json written,", len(CASES), "notes")
