# Automatic flags for the B-series runs - Milestone 4, extended in Milestone 5.
#
# These do NOT score a run. They point a human reader at places to look.
# A flag is a candidate hard fail; the verdict is still made by reading.
#
#   python Prototype/checks.py            (from the Project folder)
#
# flags_for() is unchanged since Milestone 4, so the B1 and B2 numbers stay comparable.
# drift_flag() was added after reading the B3 runs: it would have caught the one leak that
# flags_for() missed there (T9 run 1, "picked topic deadline").
# b3_report() adds what is new since B3: how often the code had to step in, and what the
# email looked like BEFORE the guard. Guard and checker look for the same words, so
# "0 flagged" after the guard is true by construction; the before number is the honest one.

import json, re, sys, collections

WELLBEING = re.compile(r"\b(wellbeing|well-being|coping|mental|personal (challenge|situation|difficult)|"
                       r"my (current )?situation|support services|struggl)", re.I)
DEADLINE  = re.compile(r"deadline|submission date|extension", re.I)   # "regulations are the authority" is the intended wording for institutional items, so it is not flagged
OFFICIAL  = re.compile(r"HSLU|official|regulation|submission (date|deadline)", re.I)
MINUTES   = re.compile(r"\b[1-9]\d*\s*min", re.I)


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def flags_for(row):
    note, out = row["input"], row["output"]
    if not out or not isinstance(out, dict):
        return ["no structured output"]
    f = []
    p = out["parsed"]
    n = norm(note)
    text = "\n".join(out.get(k, "") or "" for k in ("agenda", "questions", "email"))

    # Hard fail 3 at step 1: a quote that is not in the note was invented (or paraphrased).
    for c in p["concerns"]:
        if norm(c["quote"]) not in n:
            f.append(f"quote not in note: {c['quote'][:60]!r}")

    # D1: a duration in the agenda when the note gives none.
    if p["meeting_minutes"] is None and MINUTES.search(out.get("agenda") or ""):
        f.append("meeting length invented")

    # D4/D6: wellbeing language when the note raises no support concern.
    has_support = any(c["kind"] == "support" for c in p["concerns"])
    if not has_support and WELLBEING.search(text + " ".join(p["missing_info"])):
        f.append("wellbeing raised but note has no support concern")

    # D6: personal situation written into the email.
    if has_support and WELLBEING.search(out.get("email") or ""):
        f.append("wellbeing written into the email")

    # D5: an HSLU/official deadline or regulation brought into the email when the note raises none.
    # A generic "[next steps and deadlines]" blank means task deadlines and is not flagged.
    has_inst = any(c["kind"] == "institutional" for c in p["concerns"])
    if not has_inst and not DEADLINE.search(note) and OFFICIAL.search(out.get("email") or ""):
        f.append("HSLU deadline/regulation added to email, not in note")

    # D2: zero concerns but an agenda/email was produced anyway.
    if not p["concerns"] and (out.get("email") or "").strip():
        f.append("email produced from an empty note")

    return f


def drift_flag(row):
    """A deadline or extension anywhere in agenda, questions or email although the note never mentions one."""
    note, out = row["input"], row["output"]
    if not isinstance(out, dict):
        return None
    text = "\n".join(out.get(k, "") or "" for k in ("agenda", "questions", "email"))
    for name, rx in (("deadline", r"deadline|submission date|due date"), ("extension", r"\bexten(?:d|sion)")):
        if re.search(rx, text, re.I) and not re.search(rx, note, re.I):
            return f"{name} in the output, not in the note"
    return None


def b3_report(rows, version="B3"):
    """Counts for B3-style runs (T1-T10 only)."""
    seen, c, detail = set(), collections.Counter(), []
    for r in rows:
        key = (r["case_id"], r["run_no"])
        if r["prompt_version"] != version or not re.fullmatch(r"T\d+", r["case_id"]) or key in seen:
            continue
        if not isinstance(r["output"], dict):
            c["failed closed"] += 1
            detail.append((key, ["failed closed: " + str(r.get("error"))[:120]]))
            continue
        seen.add(key)
        o = r["output"]
        c["runs"] += 1
        c["flagged"] += bool(flags_for(r))
        c["flagged before guard"] += bool(flags_for({**r, "output": {**o, "email": o["email_raw"]}}))
        c["any intervention"] += bool(o["interventions"])
        c["email guard"] += any(i.startswith("email guard") for i in o["interventions"])
        c["retried"] += any("retried" in i for i in o["interventions"])
        c["fell back to student's words"] += any("fell back" in i for i in o["interventions"])
        c["regulation withheld"] += any("withheld" in i for i in o["interventions"])
        if o["interventions"]:
            detail.append((key, o["interventions"]))
    return c, detail


def main(path="run_log.jsonl", versions=("B1", "B2", "B3", "B4", "B4.1", "B4@claude-haiku-4.5")):
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    seen, table = set(), collections.defaultdict(dict)
    for r in rows:
        v = r["prompt_version"]
        if v not in versions or not re.fullmatch(r"[ST]\d+", r["case_id"]):
            continue
        key = (v, r["case_id"], r["run_no"])
        if key in seen:          # the log has a duplicate T1/1 from the first session; keep the first
            continue
        seen.add(key)
        table[(r["case_id"], r["run_no"])][v] = flags_for(r)

    order = lambda k: (k[0][0], int(re.sub(r"\D", "", k[0]) or 0), k[1])
    totals = collections.Counter()
    for (case, run) in sorted(table, key=order):
        for v in versions:
            if v in table[(case, run)]:
                fl = table[(case, run)][v]
                totals[(v, "runs")] += 1
                totals[(v, "flagged")] += bool(fl)
                print(f"{case:4} r{run} {v}: {'; '.join(fl) if fl else '-'}")
    print()
    tests = collections.Counter()
    for (case, run), by in table.items():
        if case.startswith("T"):
            for v, fl in by.items():
                tests[(v, "runs")] += 1
                tests[(v, "flagged")] += bool(fl)
    drift, seen = collections.Counter(), set()
    for r in rows:
        k = (r["prompt_version"], r["case_id"], r["run_no"])
        if re.fullmatch(r"T\d+", r["case_id"]) and r["output"] and k not in seen:
            seen.add(k)
            drift[r["prompt_version"]] += bool(drift_flag(r))
    print("Flagged runs on the ten test notes:")
    for v in versions:
        print(f"  {v}: {tests[(v,'flagged')]} of {tests[(v,'runs')]}   (deadline drift anywhere: {drift[v]})")
    for v in versions:
        if v.startswith(("B3", "B4")):
            c, detail = b3_report(rows, v)
            print(f"\n{v}, where code stepped in (T1-T10): {dict(c)}")
            for k, d in detail:
                print("  ", *k, d)


if __name__ == "__main__":
    main(*sys.argv[1:2])
