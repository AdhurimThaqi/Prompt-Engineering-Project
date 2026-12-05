# Counts the blind review. Put every returned answers_*.json into Blind_Review/answers/ first.
#
#   python Blind_Review/score_review.py     (from the Project folder)

import collections, glob, json, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
key = json.load(open(os.path.join(HERE, "key.json"), encoding="utf-8"))
CRITERIA = ["most important first", "fits the time", "gaps asked for", "email matches", "tone", "usable"]
import sys
FOLDER = sys.argv[1] if len(sys.argv) > 1 else "answers"   # "ai_answers" for the AI reviewers
files = sorted(glob.glob(os.path.join(HERE, FOLDER, "answers_*.json")))
if not files:
    raise SystemExit("No answers yet. Put the returned files into Blind_Review/answers/.")

scores, fails, prefs, per_note, why = collections.defaultdict(list), collections.Counter(), collections.Counter(), collections.defaultdict(list), []
for f in files:
    a = json.load(open(f, encoding="utf-8"))
    for n, k in key.items():
        for side in "XY":
            v = k[side]
            for i, c in enumerate(CRITERIA, 1):
                if a.get(f"{n}_{side}_c{i}"):
                    scores[(v, c)].append(int(a[f"{n}_{side}_c{i}"]))
            for i in range(1, 6):
                fails[(v, i)] += bool(a.get(f"{n}_{side}_f{i}"))
        p = a.get(f"{n}_pref")
        if p:
            p = k.get(p, "no difference")
            prefs[p] += 1
            per_note[k["case"]].append(p)
        if a.get(f"{n}_why"):
            why.append((k["case"], a.get("reviewer"), p, a[f"{n}_why"]))

print(f"{len(files)} reviewers\n\nPreference over all notes: {dict(prefs)}")
for case, ps in per_note.items():
    print(f"  {case}: {dict(collections.Counter(ps))}" + ("   <- reviewers disagree" if len(set(ps)) > 1 else ""))
print("\nMean score (1-5), n answers")
for c in CRITERIA:
    print(f"  {c:22}" + "   ".join(f"{v} {statistics.mean(scores[(v, c)]):.1f} (n={len(scores[(v, c)])})" if scores[(v, c)] else f"{v} -" for v in ("A1", "B4")))
print("\nSerious mistakes ticked: " + ", ".join(f"{v}: {[fails[(v, i)] for i in range(1, 6)]}" for v in ("A1", "B4")))
print("\nComments")
for w in why:
    print("  ", *w, sep=" | ")
