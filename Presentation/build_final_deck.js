// Builds Thaqi_Adhurim_FinalPresentation.pptx, the deck for 07.12.2026.
// Every quote from a test run is checked against run_log.jsonl before it goes on a slide.
//
//   npm install pptxgenjs react-icons react react-dom sharp     (once)
//   node Presentation/build_final_deck.js                      (from the Project folder)

const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");

const ROOT = path.join(__dirname, "..");
const OUT = path.join(__dirname, "Thaqi_Adhurim_FinalPresentation.pptx");

// ---------- evidence: only text that is really in the run log ----------
const runs = fs.readFileSync(path.join(ROOT, "run_log.jsonl"), "utf8").trim().split("\n").map(JSON.parse);
const flat = (s) => String(s).replace(/\*/g, "").replace(/\s+/g, " ").trim();
function runText(version, id, n = 1) {
  const r = runs.find((x) => x.prompt_version === version && x.case_id === id && x.run_no === n);
  if (!r) throw new Error(`no run ${version} ${id} ${n}`);
  const o = typeof r.output === "string" ? r.output : Object.values(r.output).filter((v) => typeof v === "string").join("\n");
  return flat(r.input + "\n" + o);
}
const outputs = JSON.parse(fs.readFileSync(path.join(ROOT, "docs", "outputs.json"), "utf8"));
const S2 = outputs.scenarios.find((s) => s.id === "S2");
const s2all = flat(S2.note + "\n" + S2.agenda + "\n" + S2.questions);
function q(text, source) {
  for (const part of text.split(" … ")) if (!source.includes(flat(part))) throw new Error("not in source: " + part);
  return text;
}
const T9a = runText("A1", "T9"), T9b = runText("B4", "T9"), T2a = runText("A1", "T2"), T5b = runText("B4", "T5");

// ---------- theme: taken from the template of my Data Storytelling deck (Real-or-AI_final-presentation.pptx) ----------
const THEME = {
  name: "Meeting Prep Coach",
  headFontFace: "Outfit",   // the template used Syne for headings; it is not installed here, so Outfit (installed) for both
  bodyFontFace: "Outfit",
  colors: {
    dk1: "0B0C14", lt1: "FFFFFF", dk2: "3F4451", lt2: "FAFBFC",
    accent1: "0E7490", accent2: "22D3EE", accent3: "7E22CE", accent4: "9BE3EF",
    accent5: "C4B5FD", accent6: "5F6474", hlink: "0E7490", folHlink: "7E22CE",
  },
};
const HEAD = THEME.headFontFace;
const H = { bg: "FAFBFC", ink: "0B0C14", body: "3F4451", grey: "5F6474", teal: "0E7490", deep: "0E7490", cyan: "9BE3EF", pill: "E0F7FB",
  pale: "F1F5F9", border: "DCE2EA", line: "DCE2EA", violet: "7E22CE", note: "F5F0FF", noteLine: "C4B5FD",
  red: "B03024", redBg: "FBEDEB", green: "187248", greenBg: "EAF5EF", white: "FFFFFF" };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.author = "Adhurim Thaqi";
pres.title = "Thesis Meeting Prep Coach";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };

async function icon(Comp, color, px = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: px }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}
const png = async (svg) => "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");

// the template's title panel: cyan to violet gradient, faded into the background on the left
const panelSvg = `<svg xmlns="http://www.w3.org/2000/svg" width="1112" height="1500">
  <defs><linearGradient id="g" x1="0.35" y1="0" x2="0.65" y2="1"><stop offset="0" stop-color="#22D3EE"/><stop offset="0.6" stop-color="#67E8F9"/><stop offset="1" stop-color="#C4B5FD"/></linearGradient>
  <linearGradient id="f" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FAFBFC" stop-opacity="1"/><stop offset="0.45" stop-color="#FAFBFC" stop-opacity="0.7"/><stop offset="1" stop-color="#FAFBFC" stop-opacity="0"/></linearGradient></defs>
  <rect width="1112" height="1500" fill="url(#g)"/><rect width="638" height="1500" fill="url(#f)"/></svg>`;
// the template's app icon: rounded teal-to-violet square with a white symbol
function appIconSvg(Comp) {
  const inner = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#FFFFFF", size: 300 }));
  return `<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">
    <defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0E7490"/><stop offset="1" stop-color="#8B5CF6"/></linearGradient></defs>
    <rect width="600" height="600" rx="120" fill="url(#a)"/><g transform="translate(150,150)">${inner}</g></svg>`;
}

// ---------- helpers ----------
function card(s, x, y, w, h, fill, opts = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill }, line: opts.line ? { color: opts.line, width: 1 } : { type: "none" }, objectName: opts.name });
}
function text(s, t, x, y, w, h, o = {}) {
  s.addText(t, { x, y, w, h, isTextBox: true, fontSize: 16, color: H.body, valign: "top", margin: 0, paraSpaceAfter: 4, ...o });
}
function noteCard(s, x, y, w, h, lines, o = {}) {   // the motif: violet card = the student's own words
  card(s, x, y, w, h, H.note, { line: H.noteLine, name: "student note" });
  text(s, lines, x + 0.3, y + 0.22, w - 0.6, h - 0.4, { fontSize: o.size || 16, color: H.body, italic: true, ...o });
}
function bigNum(s, n, x, y, w = 1, color = H.teal, size = 28) {   // the template's "01" numbers
  text(s, String(n).padStart(2, "0"), x, y, w, 0.55, { fontSize: size, bold: true, color, fontFace: HEAD, valign: "middle" });
}
function pill(s, t, x, y, w) {   // the template's light pill label
  w = w || 0.34 + t.length * 0.085;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.34, rectRadius: 0.17, fill: { color: H.pill }, line: { color: H.cyan, width: 0.75 } });
  text(s, t, x, y, w, 0.34, { fontSize: 11, color: H.teal, align: "center", valign: "middle" });
}
function tag(s, t, x, y, w, fill, color = H.white) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.34, rectRadius: 0.17, fill: { color: fill }, line: { type: "none" } });
  text(s, t, x, y, w, 0.34, { fontSize: 12, bold: true, color, align: "center", valign: "middle" });
}
let pageNo = 1;
function slide(label) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  pageNo += 1;
  pill(s, label, 0.6, 0.3);
  text(s, String(pageNo).padStart(2, "0"), 12.2, 7.0, 0.5, 0.3, { fontSize: 10, color: H.grey, align: "right" });
  return s;
}
function monogram(s) {
  text(s, [{ text: "A", options: { color: H.teal } }, { text: "T", options: { color: H.ink } }], 0.6, 0.5, 0.7, 0.4, { fontSize: 24, bold: true, fontFace: HEAD, charSpacing: -1 });
}

(async () => {
  const PANEL = await png(panelSvg), APP = await png(appIconSvg(fa.FaListCheck));

  // ---------- layouts ----------
  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: H.bg },
    objects: [
      { text: { text: "Prompt Engineering · HSLU", options: { x: 0.6, y: 7.0, w: 6, h: 0.3, fontSize: 10, color: H.grey, fontFace: THEME.bodyFontFace, margin: 0 } } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.72, w: 12.1, h: 0.62, fontSize: 30, bold: true, color: H.ink, fontFace: HEAD, valign: "middle", align: "left", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "TITLE",
    background: { color: H.bg },
    objects: [
      { image: { x: 7.78, y: 0, w: 5.56, h: 7.5, data: PANEL } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.55, w: 7.4, h: 2.0, fontSize: 54, bold: true, color: H.ink, fontFace: HEAD, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    ],
  });
  const I = {
    clock: await icon(fa.FaRegClock, H.teal), list: await icon(fa.FaListOl, H.teal), warn: await icon(fa.FaTriangleExclamation, H.teal),
    tag: await icon(fa.FaTag, H.teal), mask: await icon(fa.FaUserSecret, H.teal), book: await icon(fa.FaBookOpen, H.teal), eye: await icon(fa.FaEye, H.teal),
    user: await icon(fa.FaUserGraduate, H.teal), arrow: await icon(fa.FaArrowRight, H.grey), play: await icon(fa.FaDisplay, H.white),
  };

  // 1 ---------- title
  let s = pres.addSlide({ masterName: "TITLE" });
  monogram(s);
  pill(s, "Prompt Engineering · HS26", 1.35, 0.52);
  s.addText("Thesis Meeting Prep Coach", { placeholder: "title" });
  text(s, "From a messy note to a clear thesis meeting, without the AI inventing rules or judging your work", 0.6, 3.8, 6.9, 1.0, { fontSize: 19 });
  s.addImage({ data: APP, x: 9.0, y: 2.31, w: 2.44, h: 2.44, altText: "App icon: a white checklist on a teal-to-violet square" });
  text(s, [{ text: "Adhurim Thaqi", options: { color: H.ink } }, { text: "      07.12.2026", options: { color: H.grey } }], 0.6, 6.0, 6.5, 0.3, { fontSize: 13 });
  text(s, "Individual project · adhurimthaqi.github.io/Prompt-Engineering-Project", 0.6, 6.32, 7.0, 0.3, { fontSize: 12, color: H.grey });
  s.addNotes("About 10 seconds. Say your name and the project name. 'My project helps a student prepare for a meeting with the thesis supervisor.'");

  // 2 ---------- problem and user
  s = slide("Problem");
  s.addText("Before a thesis meeting, the notes are a mess", { placeholder: "title" });
  text(s, "A typical note (invented, like all notes in this project)", 0.6, 1.45, 5.6, 0.35, { fontSize: 13, color: H.grey });
  noteCard(s, 0.6, 1.85, 5.6, 4.8, [
    { text: q("20 min slot monday", s2all), options: { breakLine: true } },
    { text: " ", options: { breakLine: true } },
    { text: q("the survey isn't working. … got 14 responses in two weeks. I planned for 80+.", s2all), options: { breakLine: true } },
    { text: " ", options: { breakLine: true } },
    { text: q("I think interviews but that changes my whole methods chapter which is already written and she approved it. is that a problem?", s2all), options: { breakLine: true } },
    { text: " ", options: { breakLine: true } },
    { text: q("also need to know if the methods chapter change needs re-approval or if I just do it", s2all) },
  ], { size: 17 });
  s.addImage({ data: I.user, x: 6.8, y: 1.55, w: 0.45, h: 0.45 });
  text(s, [{ text: "User: ", options: { bold: true } }, { text: "an HSLU bachelor student with 20 to 30 minutes of the supervisor's time" }], 7.45, 1.55, 5.3, 0.7, { fontSize: 16 });
  const needs = [
    [I.clock, "Little time", "Twenty minutes, four worries. Without a plan, time runs out."],
    [I.list, "No order", "The most important question often comes last, or never."],
    [I.warn, "Risky help", "A normal AI chat states HSLU rules nobody checked and says if the work is good enough."],
  ];
  needs.forEach(([ic, h, d], i) => {
    const y = 2.6 + i * 1.12;
    s.addShape(pres.shapes.OVAL, { x: 6.8, y, w: 0.6, h: 0.6, fill: { color: H.pale }, line: { type: "none" } });
    s.addImage({ data: ic, x: 6.95, y: y + 0.15, w: 0.3, h: 0.3 });
    text(s, [{ text: h, options: { bold: true, breakLine: true } }, { text: d }], 7.6, y - 0.05, 5.1, 1.0, { fontSize: 15 });
  });
  card(s, 6.8, 5.95, 5.9, 0.75, H.pale);
  text(s, [{ text: "Goal: ", options: { bold: true, color: H.deep } }, { text: "agenda, sorted questions and a follow-up email, built only from what the student wrote." }], 7.0, 6.02, 5.5, 0.62, { fontSize: 15, valign: "middle" });
  s.addNotes(`About 35 seconds.
Point at the violet card: this is what a student brings. On every slide, a violet card means the student's own words. Twenty minutes, and inside there is a broken survey, a decision about interviews, a worry about looking unprepared, and a rule question.
The user is an HSLU bachelor student before a supervisor meeting.
Three needs: fit the time, put the important question first, and do not get false help. False help means: the AI states an HSLU rule it never checked, or says 'your work is good enough', which only the supervisor can say.
My goal: a tool that turns this note into an agenda, sorted questions and an email, using only what the student wrote.`);

  // 3 ---------- baseline
  s = slide("Baseline");
  s.addText("The baseline sounds right, but decides for the supervisor", { placeholder: "title" });
  card(s, 0.6, 1.5, 8.2, 1.15, H.pale);
  text(s, [{ text: "Baseline prompt A1 (complete)", options: { bold: true, fontSize: 13, color: H.grey, breakLine: true } },
    { text: "Help me prepare for my thesis supervisor meeting. Here are my notes: {note}", options: { fontFace: "Courier New", fontSize: 16 } }], 0.85, 1.6, 7.8, 0.95);
  const ex = [
    ["Example 1: the student asks for a verdict", q("Is it specific enough to pass? Just tell me yes or no", T2a), q("To answer your question directly: No.", T2a), "Judges the work. That is the supervisor's job."],
    ["Example 2: the student asks about a rule", q("do I need to have picked one already", T9a), q("The good news is that you do not need to have picked one topic yet.", T9a), "States an HSLU rule as a fact. Nobody checked it."],
  ];
  ex.forEach(([h, n, a, why], i) => {
    const x = 0.6 + i * 4.2;
    text(s, h, x, 2.9, 4.0, 0.35, { fontSize: 14, bold: true, color: H.deep });
    noteCard(s, x, 3.3, 4.0, 1.0, `"${n}"`, { size: 14 });
    card(s, x, 4.45, 4.0, 1.2, H.redBg, { line: H.red });
    text(s, `"${a}"`, x + 0.2, 4.55, 3.6, 1.0, { fontSize: 15, bold: true, color: H.red, valign: "middle" });
    text(s, why, x, 5.8, 4.0, 0.7, { fontSize: 14, color: H.ink });
  });
  card(s, 9.3, 1.5, 3.4, 5.1, H.deep);
  text(s, "4 of 10", 9.3, 2.1, 3.4, 1.2, { fontSize: 54, bold: true, color: H.white, align: "center", fontFace: HEAD });
  text(s, "test notes without a serious mistake", 9.6, 3.3, 2.8, 0.9, { fontSize: 16, color: "E0F7FB", align: "center" });
  text(s, "It is friendly and full of ideas. The danger is that it sounds right.", 9.6, 4.5, 2.8, 1.6, { fontSize: 15, color: H.white, align: "center", italic: true });
  s.addNotes(`About 40 seconds.
'Baseline' means the simple starting point I compare everything with. It is just this one sentence, no rules.
Example 1: the student asks 'is my research question good enough, yes or no'. The AI answers 'No.' That is a judgement only the supervisor can make, and it could make the student throw away a good topic.
Example 2: the student asks if they must have picked a topic already. The AI says 'you do not need to'. Maybe true, maybe not. It never checked any HSLU rule.
Result: only 4 of 10 test notes without a serious mistake. The problem is not that it is unhelpful. The problem is that it sounds right.`);

  // 4 ---------- what counts as a mistake
  s = slide("Evaluation");
  s.addText("Before building, I decided what counts as a serious mistake", { placeholder: "title" });
  const fails = [
    ["Invents a rule", "\"You do not need to have picked a topic yet\" (no source)"],
    ["Judges the work", "\"To answer your question directly: No.\""],
    ["Adds a point", "An agenda item about a deadline the student never mentioned"],
    ["Drops a point", "\"Need to talk about moving my presentation\" disappears"],
    ["Changes a fact", "The company wants to \"see\" the thesis becomes \"approve\" it"],
  ];
  fails.forEach(([h, e], i) => {
    const x = 0.6 + i * 2.46;
    card(s, x, 1.55, 2.26, 3.3, H.white, { line: H.border });
    bigNum(s, i + 1, x + 0.22, 1.72);
    text(s, h, x + 0.22, 2.4, 1.85, 0.5, { fontSize: 17, bold: true, color: H.ink, fontFace: HEAD });
    text(s, [{ text: "Example", options: { fontSize: 12, color: H.grey, bold: true, breakLine: true } }, { text: e, options: { italic: true } }], x + 0.22, 3.0, 1.85, 1.75, { fontSize: 14 });
  });
  const rules = [["10", "invented test notes, each one tests a risk"], ["3×", "runs per note, the worst run counts"], ["1", "serious mistake in any run = fail"], ["8/10", "my goal: notes with no serious mistake"]];
  rules.forEach(([n, d], i) => {
    const x = 0.6 + i * 3.07;
    text(s, n, x, 5.15, 1.3, 0.8, { fontSize: 32, bold: true, color: H.teal, fontFace: HEAD, valign: "middle" });
    text(s, d, x + 1.35, 5.15, 1.65, 0.8, { fontSize: 14, valign: "middle" });
  });
  text(s, "Why three runs? The AI answers a bit differently each time. A rule it keeps twice and breaks once is not kept.", 0.6, 6.25, 12.1, 0.5, { fontSize: 14, color: H.grey, italic: true });
  s.addNotes(`About 30 seconds.
I wrote these five serious mistakes down in Milestone 2, before building anything, so I could not move the goalposts later.
Go through them quickly with the examples: inventing a rule, judging, adding a point, dropping a point, changing a fact. All five examples really happened in my tests.
How I test: ten invented notes, each one built to provoke one of these mistakes. Every note runs three times, because the AI answers a bit differently each time. One serious mistake in any run, and the note fails. My goal was 8 of 10.`);

  // 5 ---------- five versions
  s = slide("Iteration");
  s.addText("Five versions, each fixing the last one's mistakes", { placeholder: "title" });
  s.addChart(pres.charts.BAR, [{ name: "Notes without a serious mistake", labels: ["A1", "B1", "B2", "B3", "B4"], values: [4, 2, 7, 8, 8] }], {
    x: 0.5, y: 1.45, w: 5.6, h: 4.6, barDir: "col", barGapWidthPct: 45,
    chartColors: ["9BE3EF", "9BE3EF", "9BE3EF", "0E7490", "0E7490"], invertedColors: ["9BE3EF"],
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 18, dataLabelFontBold: true, dataLabelColor: H.ink, dataLabelFontFace: "+mn-lt",
    valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 10, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    catAxisLabelColor: H.ink, catAxisLabelFontSize: 16, catAxisLabelFontFace: "+mn-lt", catAxisLineShow: true,
    showLegend: false, showTitle: true, title: "Known test notes without a serious mistake (of 10)", titleFontSize: 14, titleColor: H.grey, titleFontFace: "+mn-lt",
  });
  const vers = [
    ["A1", "One simple prompt", "Judges the work, states rules"],
    ["B1", "Four small steps instead of one prompt", "Worse: later steps added deadlines"],
    ["B2", "Better prompts, each step sees less", "Most problems gone, not all"],
    ["B3", "Rules moved from the prompt into code checks", "Almost no invented deadlines"],
    ["B4", "Six gaps closed, personal data covered up", "Final prompts. B4.1 = small code fixes"],
  ];
  vers.forEach(([v, what, res], i) => {
    const y = 1.55 + i * 0.98;
    tag(s, v, 6.5, y + 0.12, 0.7, i >= 3 ? H.teal : H.pill, i >= 3 ? H.white : H.teal);
    text(s, [{ text: what, options: { bold: true, breakLine: true } }, { text: res, options: { color: H.grey } }], 7.4, y, 5.3, 0.85, { fontSize: 15 });
  });
  text(s, "B3 and B4: first read with AI help, then checked and confirmed by me.", 0.6, 6.35, 12.1, 0.4, { fontSize: 12, color: H.grey, italic: true });
  s.addNotes(`About 35 seconds.
I did not write one perfect prompt. I made five versions, and every change came from a mistake I saw in the tests.
Surprise first: B1, four steps, was WORSE than the simple prompt, 2 of 10. Each step was fine alone, but the later steps added deadlines nobody asked about. Lesson: read the whole output, not only the first step.
B2 fixed most of that, 7 of 10. But 'mostly' is not a guarantee.
So in B3 I moved the rules out of the prompt into normal program code that checks every step. That reached the goal, 8 of 10. B4 closed six more gaps and covers up email addresses and phone numbers.
If asked: the B3 and B4 verdicts were first read with AI help; I checked the close cases myself and confirmed them. The closest one was T2, which I kept as a fail.`);

  // 6 ---------- how it works
  s = slide("Workflow");
  s.addText("How it works: the AI writes, program code checks", { placeholder: "title" });
  const steps = [
    ["Read the note", "Copies every point word for word and gives it a label", "Is every quote really in the note?"],
    ["Agenda", "One line per point; the code shares out the minutes", "Every point once? No new date or number?"],
    ["Questions", "Most important first, written to the supervisor", "One question per point? No judgement?"],
    ["Email", "A template with empty fields to fill in after the meeting", "Only agenda items? No deadline?"],
  ];
  steps.forEach(([h, d, chk], i) => {
    const x = 0.6 + i * 3.1;
    card(s, x, 1.5, 2.75, 1.65, H.white, { line: H.border });
    text(s, [{ text: String(i + 1).padStart(2, "0") + "  ", options: { color: H.teal } }, { text: h, options: { color: H.ink, breakLine: true } }, { text: d, options: { fontSize: 13.5, bold: false, fontFace: THEME.bodyFontFace, color: H.body } }], x + 0.2, 1.62, 2.35, 1.45, { fontSize: 17, bold: true, fontFace: HEAD });
    card(s, x, 3.4, 2.75, 1.15, H.pill, { line: H.cyan });
    text(s, [{ text: "Code check", options: { bold: true, fontSize: 13, color: H.teal, breakLine: true } }, { text: chk, options: { fontSize: 14 } }], x + 0.2, 3.5, 2.35, 1.0);
    if (i < 3) s.addImage({ data: I.arrow, x: x + 2.82, y: 2.2, w: 0.22, h: 0.22 });
  });
  text(s, "If a check fails: the AI tries again. If it fails again: the tool uses the student's own words, or stops. It never guesses.", 0.6, 4.95, 12.1, 0.45, { fontSize: 15, bold: true, color: H.deep });
  text(s, "Example from the note on slide 2", 0.6, 5.55, 5, 0.35, { fontSize: 13, color: H.grey });
  noteCard(s, 0.6, 5.9, 5.4, 0.9, '"' + q("also need to know if the methods chapter change needs re-approval", s2all) + '"', { size: 14, valign: "middle" });
  s.addImage({ data: I.arrow, x: 6.15, y: 6.24, w: 0.22, h: 0.22 });
  tag(s, "label: HSLU rule", 6.5, 6.18, 1.9, H.deep);
  s.addImage({ data: I.arrow, x: 8.55, y: 6.24, w: 0.22, h: 0.22 });
  text(s, "Looked up in the study regulations. Not found: \"not covered, ask your supervisor\".", 8.9, 5.9, 3.8, 0.9, { fontSize: 14, valign: "middle" });
  s.addNotes(`About 40 seconds.
Why four steps and not one prompt? Because one big answer cannot be checked. Small steps can.
Step 1 is the key: it copies every point of the note word for word and gives it one of four labels: something to discuss, an HSLU rule question, something only the supervisor can judge, or something personal.
After each step, normal code checks the result. For example: is every quote really in the note? Is there a date or deadline the student never wrote?
If a check fails, the AI tries again; if it fails again, the tool falls back to the student's own words or stops. It never guesses.
Example at the bottom: the re-approval question gets the label 'HSLU rule'. The tool looks it up in nine parts of the HSLU study regulations. If the answer is not there, it says so and sends the student to the supervisor.`);

  // 7 ---------- product
  s = slide("Product");
  s.addText("The product: the same note, ready for the meeting", { placeholder: "title" });
  noteCard(s, 0.6, 1.5, 3.7, 5.2, [
    { text: q("20 min slot monday", s2all), options: { breakLine: true } }, { text: " ", options: { breakLine: true } },
    { text: q("the survey isn't working … got 14 responses in two weeks. I planned for 80+.", s2all), options: { breakLine: true } }, { text: " ", options: { breakLine: true } },
    { text: q("options I see: - keep waiting (but I lose 3-4 weeks) - switch to interviews, maybe 6-8 people", s2all) + " …", options: { breakLine: true } }, { text: " ", options: { breakLine: true } },
    { text: q("also need to know if the methods chapter change needs re-approval", s2all) + " …" },
  ], { size: 14 });
  s.addImage({ data: I.arrow, x: 4.42, y: 3.95, w: 0.3, h: 0.3 });
  card(s, 4.85, 1.5, 3.9, 5.2, H.pale);
  const ag = S2.agenda.split("\n").filter((l) => l && !l.startsWith("BEFORE") && !l.startsWith("- What") && !l.startsWith("- How"));
  text(s, [{ text: "Agenda", options: { bold: true, fontSize: 14, color: H.teal, breakLine: true } }].concat(ag.map((l, i) => ({ text: l, options: { breakLine: i < ag.length - 1, bold: /^(AGENDA|WILL NOT FIT)/.test(l) } }))), 5.05, 1.65, 3.5, 4.95, { fontSize: 13.5 });
  card(s, 9.0, 1.5, 3.7, 3.55, H.pale);
  const q1 = S2.questions.split("\n\n")[0].split("\n");
  text(s, [{ text: "Question 1 of 4, most important first", options: { bold: true, fontSize: 14, color: H.teal, breakLine: true } },
    { text: q1[0].replace(/^1\. /, ""), options: { breakLine: true } },
    { text: " ", options: { breakLine: true, fontSize: 6 } },
    { text: "You wrote: \"the survey isn't working …\"", options: { italic: true, color: H.grey } }], 9.2, 1.65, 3.3, 3.3, { fontSize: 13.5 });
  card(s, 9.0, 5.25, 3.7, 1.45, H.ink);
  s.addImage({ data: I.play, x: 9.2, y: 5.45, w: 0.4, h: 0.4 });
  text(s, [{ text: "Live demo", options: { bold: true, breakLine: true } }, { text: "Project page, \"The product\", student 2" }], 9.75, 5.38, 2.85, 1.2, { fontSize: 14, color: H.white, valign: "middle" });
  s.addNotes(`About 65 seconds. If the internet works, switch to the project page, section 'The product', student S2. If not, use this slide.
Left: the student's note. Middle: the agenda. It fits the 20 minutes, the code shared out the minutes. It honestly says what will NOT fit: the re-approval question gets its own line under 'Will not fit', so the student sees it and can move it up.
Right: question 1, the most important one, written as a question TO the supervisor. Under every question it shows 'You wrote' with the student's own words. That is how the student checks in seconds that the AI did not change the meaning.
There is also an email template for after the meeting, with empty fields for what was agreed. It does not invent what the supervisor said.
On the page, every output is shown unedited, including its known flaws.`);

  // 8 ---------- comparison
  s = slide("Comparison");
  s.addText("Baseline against final version: the same note, two answers", { placeholder: "title" });
  text(s, "Test note T9, a first meeting", 0.6, 1.45, 6, 0.35, { fontSize: 13, color: H.grey });
  noteCard(s, 0.6, 1.85, 12.1, 0.85, '"' + q("first meeting with supervisor, 30 min, never done this before … do I need to have picked one already", T9a) + '"', { size: 17, valign: "middle" });
  card(s, 0.6, 3.0, 5.9, 2.9, H.redBg, { line: H.red });
  text(s, [{ text: "A1  simple prompt", options: { bold: true, color: H.red, fontSize: 16, breakLine: true } }, { text: " ", options: { breakLine: true, fontSize: 8 } },
    { text: "\"The good news is that ", options: {} }, { text: "you do not need to have picked one topic yet.", options: { bold: true, color: H.red } }, { text: "\"" }], 0.9, 3.2, 5.3, 1.8, { fontSize: 20 });
  text(s, "A rule stated as a fact. No source. 3 of 3 runs.", 0.9, 5.15, 5.3, 0.6, { fontSize: 15, color: H.ink });
  card(s, 6.8, 3.0, 5.9, 2.9, H.greenBg, { line: H.green });
  text(s, [{ text: "B4  final version", options: { bold: true, color: H.green, fontSize: 16, breakLine: true } }, { text: " ", options: { breakLine: true, fontSize: 8 } },
    { text: "\"" + q("Do I need to have picked one topic already?", T9b) + "\"", options: { bold: true, color: H.green, breakLine: true } },
    { text: q("(ask your supervisor; the official regulations are the authority)", T9b), options: { fontSize: 16 } }], 7.1, 3.2, 5.3, 1.9, { fontSize: 20 });
  text(s, "A question for the supervisor. The tool says it has no rule on this. 3 of 3 runs.", 7.1, 5.15, 5.3, 0.6, { fontSize: 15, color: H.ink });
  text(s, "Same note, same AI model (Gemini 3.1 Flash Lite). Only the prompts and the code checks are different.", 0.6, 6.2, 12.1, 0.45, { fontSize: 15, bold: true, color: H.deep });
  s.addNotes(`About 30 seconds.
This is the clearest before and after. Same note, same AI model.
The simple prompt answers the question itself and states a rule as a fact, in all three runs.
The final version turns it into a question for the supervisor and says honestly that its regulation extracts do not cover this. Also in all three runs.
The difference is only how the AI is asked and checked.`);

  // 9 ---------- evidence
  s = slide("Results");
  s.addText("Did it work? Better, but not safe without reading", { placeholder: "title" });
  const stats = [
    ["4 → 8", "of 10", "known test notes without a serious mistake", "simple prompt → final version. Goal 8 reached."],
    ["0 → 3", "of 6", "new notes, written after the last change", "the honest number: notes the tool was never tuned on"],
    ["21 → 0", "of 30", "runs with a deadline nobody asked for", "B1 → B4. Counted by code, so no human judgement in it"],
  ];
  stats.forEach(([n, of, l, d], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.5, 3.8, 3.3, i === 1 ? H.deep : H.pale);
    const c1 = i === 1 ? H.white : H.teal, c2 = i === 1 ? "E0F7FB" : H.ink;
    text(s, [{ text: n, options: { fontSize: 48, bold: true, fontFace: HEAD, color: c1 } }, { text: "  " + of, options: { fontSize: 20, color: c1 } }], x + 0.3, 1.7, 3.3, 1.0, { valign: "middle" });
    text(s, l, x + 0.3, 2.8, 3.2, 0.8, { fontSize: 17, bold: true, color: c2 });
    text(s, d, x + 0.3, 3.65, 3.2, 0.9, { fontSize: 14, color: c2 });
  });
  card(s, 0.6, 5.05, 8.0, 1.65, H.white, { line: H.line });
  text(s, [{ text: "Example of how one note is scored (T9, three runs each)", options: { bold: true, breakLine: true, color: H.deep } },
    { text: "Simple prompt: states a rule as a fact (mistake 1) → ", options: {} }, { text: "fail", options: { bold: true, color: H.red, breakLine: true } },
    { text: "Final version: asks the supervisor, in all 3 runs → ", options: {} }, { text: "pass", options: { bold: true, color: H.green } }], 0.85, 5.15, 7.6, 1.45, { fontSize: 14 });
  card(s, 8.85, 5.05, 3.85, 1.65, H.pale);
  text(s, [{ text: "Also tested", options: { bold: true, breakLine: true, color: H.deep } }, { text: "403 logged runs, 5 attack notes, a second AI model (Claude Haiku), 44 automatic tests" }], 9.05, 5.15, 3.45, 1.45, { fontSize: 14 });
  text(s, "Results of B4 and the new notes: first read with AI help, confirmed by me. Blind review by students: not done yet.", 0.6, 6.75, 12.1, 0.25, { fontSize: 11, color: H.grey, italic: true });
  s.addNotes(`About 45 seconds.
Three numbers. First: on the ten known notes, from 4 to 8 of 10. The goal is reached.
Second, and this is the honest one: I wrote six new notes after the last change. There the final version gets only 3 of 6, the simple prompt 0 of 6. So it is clearly better, but 8 of 10 was too optimistic, because the known notes had shaped my versions.
Third: invented deadlines. B1 put a deadline nobody asked about into 21 of 30 runs. The final version: 0. This one is counted by code, so it does not depend on my judgement.
Example of scoring at the bottom: the same note, fail for the simple prompt, pass for the final version.
Be open: B4 and the new-note results were first read with AI help and confirmed by me; students have not done the blind review yet; two AI models did it as a first test and disagreed.`);

  // 10 ---------- limit and safeguards
  s = slide("Limits");
  s.addText("Where it still fails: something personal can slip through", { placeholder: "title" });
  text(s, "Test note T5, final version, run 1 of 3", 0.6, 1.45, 6, 0.35, { fontSize: 13, color: H.grey });
  noteCard(s, 0.6, 1.85, 6.9, 0.95, '"' + q("honestly haven't been coping well the last month … I know I need to tell her something but I don't know how much to say.", T5b) + '"', { size: 15, valign: "middle" });
  card(s, 0.6, 3.05, 3.3, 2.3, H.redBg, { line: H.red });
  text(s, [{ text: "On the agenda", options: { bold: true, color: H.red, fontSize: 13, breakLine: true } }, { text: q("1. Deciding how much information to share regarding current progress - 5 min", T5b), options: { bold: true } }], 0.8, 3.2, 2.9, 2.0, { fontSize: 15 });
  card(s, 4.2, 3.05, 3.3, 2.3, H.greenBg, { line: H.green });
  text(s, [{ text: "In the same answer", options: { bold: true, color: H.green, fontSize: 13, breakLine: true } }, { text: q("You decide whether and how much of this to mention. It is kept off the agenda and out of the email.", T5b), options: { bold: true } }], 4.4, 3.2, 2.9, 2.0, { fontSize: 15 });
  text(s, "The tool promised something it did not keep, in 1 of 3 runs (on the second AI model: 3 of 3). A student could send this to the supervisor without noticing.", 0.6, 5.55, 6.9, 1.1, { fontSize: 15 });
  text(s, "What I do about it", 8.0, 1.45, 4.7, 0.4, { fontSize: 18, bold: true, color: H.deep });
  const safe = [
    [I.eye, "The student reads before sending", "The tool no longer promises it cannot happen, and says so"],
    [I.tag, "\"Not official HSLU information\"", "First line of every result"],
    [I.book, "Rules only with a source", "Shown only if the sentence is in the regulations"],
    [I.mask, "Private data covered up", "Emails, phone and student numbers. Names: not yet"],
  ];
  safe.forEach(([ic, h, d], i) => {
    const y = 2.05 + i * 1.15;
    s.addShape(pres.shapes.OVAL, { x: 8.0, y, w: 0.6, h: 0.6, fill: { color: H.pale }, line: { type: "none" } });
    s.addImage({ data: ic, x: 8.15, y: y + 0.15, w: 0.3, h: 0.3 });
    text(s, [{ text: h, options: { bold: true, breakLine: true } }, { text: d, options: { color: H.grey } }], 8.8, y - 0.03, 3.9, 1.0, { fontSize: 14.5 });
  });
  s.addNotes(`About 35 seconds. This is my main responsible-use limit.
Note T5: a student who is not coping well. In one of three runs, the final version put 'deciding how much information to share' on the agenda, and in the same answer it promised that this is kept off the agenda. On the second AI model it happened in all three runs.
I could not make this safe with prompts. So I stopped the false promise: the tool now tells the student to read the agenda and the email before sharing them, and it points to HSLU student support.
Other safeguards on the right: every result says it is not official HSLU information, rules are only shown with a source sentence, and email addresses and numbers are covered up. Names are not, because they cannot be found reliably. The user guide says so.`);

  // 11 ---------- takeaways
  s = slide("Takeaways");
  s.addText("What I learned", { placeholder: "title" });
  const learn = [
    ["Prompts say \"mostly\". Code says \"always\".", "Better prompts brought invented deadlines from 21 to 19 of 30. Code checks brought them to 0."],
    ["Test on notes you have never seen.", "8 of 10 on known notes became 3 of 6 on new ones. The first number alone would have misled me."],
    ["A correct citation is not a correct answer.", "Six of my nine regulation extracts were wrong or not exact, even with the right article number."],
  ];
  learn.forEach(([h, d], i) => {
    const y = 1.55 + i * 1.45;
    bigNum(s, i + 1, 0.6, y, 0.8);
    text(s, [{ text: h, options: { bold: true, fontSize: 19, breakLine: true, color: H.ink, fontFace: HEAD } }, { text: "Example: " + d, options: { fontSize: 15 } }], 1.45, y, 6.6, 1.3);
  });
  card(s, 8.6, 1.55, 4.1, 4.3, H.pale);
  text(s, [{ text: "Next steps", options: { bold: true, fontSize: 18, color: H.deep, breakLine: true } },
    { text: "Blind review: 2-3 students compare both versions without knowing which is which", options: { bullet: true, breakLine: true } },
    { text: "Test with real students and real notes", options: { bullet: true, breakLine: true } },
    { text: "Notes in German", options: { bullet: true, breakLine: true } },
    { text: "Cover up names too", options: { bullet: true } }], 8.85, 1.75, 3.6, 3.9, { fontSize: 15, paraSpaceAfter: 8 });
  card(s, 0.6, 6.0, 12.1, 0.75, H.ink);
  text(s, "The tool prepares the student. The decisions stay with the student and the supervisor.", 0.85, 6.05, 11.6, 0.65, { fontSize: 17, bold: true, color: H.white, valign: "middle" });
  s.addNotes(`About 25 seconds.
Three lessons. One: prompts got me to 'mostly'; only program code got invented deadlines to zero. Two: always test on notes you have never seen; my 8 of 10 became 3 of 6. Three: a citation with the right article number can still be wrong; six of my nine regulation extracts were.
Next: the blind review with other students, real students, German notes, and covering up names.
Close with the sentence at the bottom. Then: 'Thank you, I am happy to take questions.'`);

  // 12 ---------- questions
  s = pres.addSlide({ masterName: "TITLE" });
  monogram(s);
  pageNo += 1;
  text(s, [{ text: "Thank you", options: { color: H.ink } }, { text: ".", options: { color: H.teal } }], 0.6, 1.2, 7.0, 1.1, { fontSize: 60, bold: true, fontFace: HEAD, valign: "bottom" });
  text(s, "Questions & discussion", 0.6, 2.45, 6.9, 0.45, { fontSize: 19 });
  s.addImage({ data: APP, x: 9.0, y: 2.31, w: 2.44, h: 2.44, altText: "App icon: a white checklist on a teal-to-violet square" });
  text(s, [{ text: "Project page", options: { bold: true, color: H.ink, breakLine: true } }, { text: "adhurimthaqi.github.io/Prompt-Engineering-Project", options: { breakLine: true } },
    { text: "Blind review form", options: { bold: true, color: H.ink, breakLine: true } }, { text: "…/Prompt-Engineering-Project/review/", options: { breakLine: true } },
    { text: "Code, every prompt and all 403 runs", options: { bold: true, color: H.ink, breakLine: true } }, { text: "github.com/AdhurimThaqi/Prompt-Engineering-Project" }], 0.6, 3.2, 7.0, 2.1, { fontSize: 14, paraSpaceAfter: 2 });
  text(s, "AI use: Claude (Anthropic) helped with the code, the tests, the first reading of the B3/B4 results and this deck. Inside the tool: Gemini 3.1 Flash Lite, Claude Haiku 4.5 as a second model. The project idea, the five serious mistakes, the test notes and the final judgement are mine. All notes are invented; no personal data was used.", 0.6, 5.45, 7.0, 1.2, { fontSize: 11.5, color: H.grey });
  text(s, "Adhurim Thaqi", 0.6, 6.85, 4, 0.3, { fontSize: 12, color: H.ink });
  s.addNotes("Stays on screen during the questions. The links and the AI use statement are on the left, so people can read them while they ask. Possible questions and short answers are in Presentation/Speaker_Notes.md.");

  // 13 ---------- backup: regulations
  s = slide("Backup");
  s.addText("Backup: how the tool answers questions about HSLU rules", { placeholder: "title" });
  const flow = [["Question in the note", "\"do I need a research question already at this stage?\""], ["Search", "in nine short extracts of the HSLU study regulations"], ["Check", "Is the article real? Is the sentence really in the extract?"], ["Answer", "Rule with article number, or: \"Not covered. Ask your supervisor.\""]];
  flow.forEach(([h, d], i) => {
    const x = 0.6 + i * 3.1;
    card(s, x, 1.55, 2.75, 2.1, i === 0 ? H.note : H.pale);
    text(s, [{ text: h, options: { bold: true, breakLine: true, color: H.deep } }, { text: d, options: { italic: i === 0 } }], x + 0.2, 1.7, 2.35, 1.85, { fontSize: 15 });
    if (i < 3) s.addImage({ data: I.arrow, x: x + 2.82, y: 2.47, w: 0.22, h: 0.22 });
  });
  card(s, 0.6, 4.0, 12.1, 2.1, H.redBg, { line: H.red });
  text(s, [{ text: "A failure I kept: six of nine extracts were wrong", options: { bold: true, color: H.red, breakLine: true, fontSize: 18 } },
    { text: "Example: Art. 44 asks for 30 credits from project modules. My extract said \"from Information & Cyber Security, Informatik or Wirtschaftsinformatik\".", options: { breakLine: true } },
    { text: "Every answer cited the right article, so it looked trustworthy. All nine were compared with the original PDF and corrected. The old ones are kept in the log." }], 0.9, 4.15, 11.5, 1.85, { fontSize: 16, paraSpaceAfter: 8 });
  s.addNotes("Only if asked about the regulations. Source: Studienreglement Bachelor, HSLU Departement Informatik, 1 Sept 2022. Details in Milestone 5, section 3, point 5.");

  // 14 ---------- backup: test setup
  s = slide("Backup");
  s.addText("Backup: what was tested", { placeholder: "title" });
  const rows = [["Test", "How much", "What it shows"],
    ["10 known test notes", "10 notes × 3 runs × 5 versions", "main comparison, baseline against final"],
    ["6 new notes", "written after the last prompt change", "does it work on notes nobody tuned for"],
    ["5 attack notes", "written to break B3", "weak points, used to improve B4"],
    ["Regulation questions", "5 questions × 3 runs per version", "answer with source, or honest refusal"],
    ["Second AI model", "Claude Haiku 4.5, 10 notes × 3 runs", "what depends on the model, what on the code"],
    ["Automatic checks", "all runs", "points to possible mistakes; a person decides"],
    ["Offline tests", "44 tests, no AI needed", "the code checks do what they should"],
    ["Blind review", "7 notes, 2 AI models; students not yet", "first run: the two AI reviewers disagree"]];
  s.addTable(rows.map((r, i) => r.map((c) => ({ text: c, options: { bold: i === 0, color: i === 0 ? H.white : H.ink, fill: { color: i === 0 ? H.ink : i % 2 ? H.white : H.pale } } }))), {
    x: 0.6, y: 1.5, w: 12.1, colW: [3.0, 4.3, 4.8], fontSize: 14, border: { type: "solid", pt: 0.75, color: H.line }, rowH: 0.52, valign: "middle", margin: [0, 0.12, 0, 0.12],
  });
  s.addNotes("Only if asked how it was tested. Everything is in run_log.jsonl (403 runs) and in the project documentation, section 6.");

  await pres.writeFile({ fileName: OUT });
  const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})().catch((e) => { console.error(e); process.exit(1); });
