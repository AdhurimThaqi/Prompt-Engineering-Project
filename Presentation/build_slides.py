"""Builds Slides_to_fill.pptx: layout, real test outputs and charts, but no slide text.

Course rule (week 9): no AI for the slide text. Titles and text fields stay empty.
Every quoted text is checked against run_log.jsonl before it goes on a slide.
Do not run again after you started writing: it would replace your file (it refuses).
"""
import json
import os
import sys

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Slides_to_fill.pptx")
if os.path.exists(OUT) and "--force" not in sys.argv:
    sys.exit("Slides_to_fill.pptx is already there. Use --force only if you have not written in it.")

rows = [json.loads(line) for line in open(os.path.join(HERE, "..", "run_log.jsonl"), encoding="utf-8")]
data = json.load(open(os.path.join(HERE, "..", "docs", "outputs.json"), encoding="utf-8"))
S2 = next(s for s in data["scenarios"] if s["id"] == "S2")


def run(version, case):
    x = next(r for r in rows if (r["prompt_version"], r["case_id"], r["run_no"]) == (version, case, 1))
    o = x["output"]
    text = o if isinstance(o, str) else "\n".join(v for v in o.values() if isinstance(v, str))
    return " ".join((x["input"] + "\n" + text).replace("*", "").split())


def quote(text, source):
    """Only text that really stands in the source."""
    for part in text.split(" ... "):
        assert " ".join(part.split()) in source, part
    return text


TEAL, INK, GREY = RGBColor(0x0E, 0x74, 0x90), RGBColor(0x14, 0x1B, 0x26), RGBColor(0x58, 0x62, 0x71)
RED, GREEN, NOTE = RGBColor(0xB0, 0x30, 0x24), RGBColor(0x18, 0x72, 0x48), RGBColor(0xFF, 0xF6, 0xD6)
PALE, WHITE = RGBColor(0xEE, 0xF4, 0xF6), RGBColor(255, 255, 255)
FONT = "Segoe UI"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
layout = prs.slide_layouts[1]  # title + content: empty fields are invisible in the show
BLANK_FIELD = prs.slide_layouts[5]  # title only


def typed(shape, size, bold=False):
    """Font for the words that are typed in later."""
    body = shape.text_frame._txBody
    st = body.find(qn("a:lstStyle"))
    if st is None:
        st = etree.SubElement(body, qn("a:lstStyle"))
        body.remove(st)
        body.insert(1, st)
    for old in list(st):
        st.remove(old)
    lvl = etree.SubElement(st, qn("a:lvl1pPr"), algn="l")
    r = etree.SubElement(lvl, qn("a:defRPr"), sz=str(size * 100), b="1" if bold else "0")
    etree.SubElement(etree.SubElement(r, qn("a:solidFill")), qn("a:srgbClr"), val=str(INK))
    etree.SubElement(r, qn("a:latin"), typeface=FONT)


def slide(notes, body=None):
    s = prs.slides.add_slide(layout if body else BLANK_FIELD)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.7), Inches(0.4), Inches(11.9), Inches(1.0)
    t.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    typed(t, 36, True)
    if body:
        b = s.placeholders[1]
        b.left, b.top, b.width, b.height = [Inches(v) for v in body]
        typed(b, 24)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.18), prs.slide_height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = TEAL
    bar.line.fill.background()
    s.notes_slide.notes_text_frame.text = notes
    return s


def box(s, x, y, w, h, paras, fill=WHITE, line=None, size=20):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    b.shadow.inherit = False
    b.fill.solid()
    b.fill.fore_color.rgb = fill
    if line is None:
        b.line.fill.background()
    else:
        b.line.color.rgb, b.line.width = line, Pt(2)
    f = b.text_frame
    f.word_wrap, f.vertical_anchor = True, MSO_ANCHOR.MIDDLE
    f.margin_left = f.margin_right = Inches(0.2)
    typed(b, size)
    for i, para in enumerate(paras):
        if para == "":
            continue
        p = f.paragraphs[0] if i == 0 else f.add_paragraph()
        p.alignment = 1
        p.space_after = Pt(6)
        for text, color, bold in (para if isinstance(para, list) else [(para, INK, False)]):
            r = p.add_run()
            r.text = text
            r.font.size, r.font.name, r.font.bold, r.font.color.rgb = Pt(size), FONT, bold, color
    return b


def chart(s, x, y, w, h, cats, vals, top, colors, size=20):
    d = CategoryChartData()
    d.categories = cats
    d.add_series("", vals)
    c = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), d).chart
    c.has_legend = c.has_title = False
    c.value_axis.visible = c.value_axis.has_major_gridlines = False
    c.value_axis.minimum_scale, c.value_axis.maximum_scale = 0, top
    c.category_axis.tick_labels.font.size, c.category_axis.tick_labels.font.name = Pt(size), FONT
    c.category_axis.format.line.color.rgb = GREY
    pl = c.plots[0]
    pl.gap_width, pl.has_data_labels = 45, True
    pl.data_labels.font.size, pl.data_labels.font.bold, pl.data_labels.font.name = Pt(size + 6), True, FONT
    pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    for i, col in enumerate(colors):
        f = pl.series[0].points[i].format.fill
        f.solid()
        f.fore_color.rgb = col


a1, b4 = run("A1", "T9"), run("B4", "T9")
t5 = run("B4", "T5")
s2 = " ".join(S2["note"].split())

# 1 problem and user
s = slide("0:50. Problem and user.\nShow: a messy note. Say who it is for and why it is hard.\n"
          "Source: Documentation, section 2. The note is scenario S2, word for word, shortened at the dots.",
          (7.3, 1.8, 5.4, 4.6))
box(s, 0.7, 1.8, 6.2, 4.6, [quote("20 min slot monday", s2), quote("the survey isn't working.", s2) + " ...",
    quote("I think interviews but that changes my whole methods chapter which is already written and she approved it. is that a problem?", s2) + " ...",
    quote("also need to know if the methods chapter change needs re-approval or if I just do it", s2)], NOTE, size=22)

# 2 baseline
prompt = "Help me prepare for my thesis supervisor meeting. Here are my notes:"
assert prompt in open(os.path.join(HERE, "..", "Prompt_Folder", "Prompt_Log.md"), encoding="utf-8").read()
s = slide("0:40. Baseline = the simple starting prompt. Explain the word.\n"
          "The box is the complete A1 prompt. Say why a nice-looking answer can be dangerous.\n"
          "Source: Prompt_Log, A1.", (0.7, 4.2, 11.9, 2.4))
box(s, 0.7, 1.8, 11.9, 1.9, [prompt, "{note}"], PALE, GREY, 26)

# 3 workflow
s = slide("1:00. Prompt and workflow design.\nBlue = AI step, green = check by code. Write your own short words in the boxes.\n"
          "Facts: 1 read and label every point, copied word for word. 2 agenda, code gives the minutes. 3 questions. "
          "4 email with empty fields. Each check: try again, then the student's own words, or stop.\n"
          "Also say one change and its reason (B2 to B3: rules moved from the prompt into code).\n"
          "Source: Documentation, section 3.")
for i in range(4):
    x = 0.7 + i * 3.05
    box(s, x, 2.0, 2.65, 1.7, [[(str(i + 1), TEAL, True)]], PALE, TEAL, 24)
    box(s, x, 4.4, 2.65, 1.5, [""], WHITE, GREEN, 20)
    ln = s.shapes.add_connector(1, Inches(x + 1.325), Inches(3.7), Inches(x + 1.325), Inches(4.4))
    ln.line.color.rgb, ln.line.width = GREEN, Pt(2)
    if i < 3:
        ln = s.shapes.add_connector(1, Inches(x + 2.65), Inches(2.85), Inches(x + 3.05), Inches(2.85))
        ln.line.color.rgb, ln.line.width = TEAL, Pt(2)

# 4 product
s = slide("1:20. Demo. Open the page, section \"The product\", middle student (S2), and show agenda, questions, \"You wrote\".\n"
          "Page: https://adhurimthaqi.github.io/Prompt-Engineering-Project/\n"
          "No internet: double-click demo_offline.bat. If that also fails: this slide is the backup.\n"
          "Left: S2 note. Right: agenda from B4.1, run 1, word for word.")
ag = S2["agenda"].split("\n")
box(s, 0.7, 1.7, 4.6, 5.2, [quote("the survey isn't working. ... at 14 I can't really say anything statistically.", s2),
    quote("I think interviews but that changes my whole methods chapter", s2) + " ...",
    quote("also need to know if the methods chapter change needs re-approval", s2) + " ..."], NOTE, size=20)
box(s, 5.7, 1.7, 6.9, 5.2, [x for x in ag if x][:8], PALE, TEAL, 19)

# 5 comparison
s = slide("0:50. One clear comparison: same note (T9), simple prompt against final workflow (B4), run 1.\n"
          "Red is stated as a fact, nobody checked it. Green is a question for the supervisor. 3 of 3 runs on both sides.\n"
          "Bold was removed in the left text, nothing else.")
box(s, 0.7, 1.6, 11.9, 0.9, [quote("first meeting with supervisor ... do I need to have picked one already", a1)], NOTE, size=22)
box(s, 0.7, 2.8, 5.75, 3.7, [[("A1", RED, True)], [("The good news is that ", INK, False),
    (quote("you do not need to have picked one topic yet.", a1), RED, True)]], WHITE, RED, 26)
box(s, 6.85, 2.8, 5.75, 3.7, [[("B4", GREEN, True)], [(quote("Do I need to have picked one topic already?", b4), GREEN, True)],
    quote("(ask your supervisor; the official regulations are the authority)", b4)], WHITE, GREEN, 26)

# 6 evaluation
known = [4, 2, 7, 8, 8]
s = slide("1:10. Evaluation. Left: 10 known notes without a serious mistake (goal 8). Right: 6 new notes.\n"
          "Always say both: 8 of 10 AND 3 of 6. 3 runs per note, the worst run counts.\n"
          "The stars are the numbers you have not confirmed. Remove a star only after you read the outputs. "
          "Right-click, Edit Data, if a number changes.\n"
          "Write your own labels in the two text fields (what is counted, what the star means).\n"
          "If the blind review is done: one sentence with the real result.")
chart(s, 0.7, 2.4, 7.2, 3.9, ["A1", "B1", "B2", "B3 *", "B4 *"], known, 10, [GREY, GREY, GREY, TEAL, TEAL])
chart(s, 8.7, 2.4, 3.9, 3.9, ["A1 *", "B4 *"], [0, 3], 10, [GREY, TEAL])
for x, w in ((0.7, 7.2), (8.7, 3.9)):
    box(s, x, 1.6, w, 0.7, [""], PALE, size=20)

# 7 limit
s = slide("0:50. One important responsible-use limit, and what you take from it.\n"
          "Note T5, B4, run 1. The tool says it keeps the personal part off the agenda, and in the same answer it is on the agenda. "
          "It happened in 1 of 3 runs (second model: 3 of 3).\n"
          "So: do not promise it. The student must read before sending.", (0.7, 5.3, 11.9, 1.5))
box(s, 0.7, 1.6, 11.9, 0.95, [quote("I know I need to tell her something but I don't know how much to say.", t5)], NOTE, size=22)
box(s, 0.7, 2.8, 5.75, 2.2, [[(quote("1. Deciding how much information to share regarding current progress - 5 min", t5), RED, True)]], WHITE, RED, 22)
box(s, 6.85, 2.8, 5.75, 2.2, [[(quote("You decide whether and how much of this to mention. It is kept off the agenda and out of the email.", t5), GREEN, True)]], WHITE, GREEN, 22)

# 8 AI disclosure
slide("Stays on screen during the questions (not counted in the 7 minutes).\n"
      "The syllabus wants a short AI-use disclosure for every assessed task: tools, what for, your decisions and checks, what stays open.\n"
      "Facts to use: Documentation, section 10. Also say that the layout, charts and figures of this deck were made with Claude "
      "and that the words are yours.", (0.7, 1.8, 11.9, 4.8))

# 9 backup
f = data["meta"]["flagged"]
s = slide("Backup, only for questions. Runs (of 30) where a deadline appears out of nowhere: B1, B2, B3, B4. Counted by code (checks.py), so no star.")
chart(s, 0.7, 1.7, 11.9, 5.0, ["B1", "B2", "B3", "B4"], [f[v]["drift"] for v in ("B1", "B2", "B3", "B4")], 30, [GREY, GREY, TEAL, TEAL], 24)

prs.save(OUT)
print("written", OUT, len(prs.slides), "slides")
