# cite.seoryon.com — the deterministic scorer, ported verbatim

**TL;DR:** copy the JS block below to a file, run `node cite-score.js <textfile> ["target question"] [en|de|fr]` → JSON. It is a line-by-line port of the scoring core of `https://cite.seoryon.com/app.js` (fetched 2026-07-16, HTTP 200, 70,095 bytes, unminified). Same text → same score as the web tool.

**Do not "fix" the quirks** (`b= `, the dead year branch, headings-as-sentences, permissive soft headings, empty-first-para `+0.08`). They are shipped behaviour, they are marked `quirk N` inline below, and parity is the only thing this layer sells. SKILL.md `## Known quirks` documents them for the reader.

**Never hand-compute this.** Flesch syllable counts, ordered regex alternation and paragraph flushing do not survive mental arithmetic over 800 words.

```js
#!/usr/bin/env node
/* Verbatim port of the scoring core of https://cite.seoryon.com/app.js (2026-07-16).
   Quirks preserved deliberately. Usage: node cite-score.js <file> [targetQ] [lang] */
"use strict";
const fs = require("fs");
const FACTORS = [{ key: "answerFirst", weight: 20 }, { key: "qa", weight: 18 },
  { key: "extractable", weight: 15 }, { key: "data", weight: 15 }, { key: "scan", weight: 12 },
  { key: "read", weight: 12 }, { key: "direct", weight: 8 }];
const MIN_WORDS = 40;
const DEP_OPENERS = new Set([
  "this","that","these","those","it","they","he","she","however","also","but","and","so","then",
  "therefore","thus","which","such","additionally","moreover","furthermore","meanwhile","instead",
  "besides","hence","consequently",
  "dies","diese","dieser","dieses","das","es","sie","er","jedoch","aber","und","deshalb","daher",
  "außerdem","zudem","dadurch","somit","trotzdem","dennoch","also",
  "ce","cette","ces","cela","ça","il","elle","ils","elles","cependant","mais","et","donc","ainsi",
  "aussi","néanmoins","toutefois","or"]);
const FILLER_INTROS = ["in this article","in this post","in this guide","in this blog","in today's",
  "in today","we all know","have you ever","welcome to","let's face it","when it comes to",
  "in the world of","nowadays","in recent years","imagine","in diesem artikel","in diesem beitrag",
  "in diesem leitfaden","willkommen","heutzutage","in der heutigen","hast du dich je","wenn es um",
  "stell dir vor","dans cet article","dans ce guide","dans ce billet","de nos jours","bienvenue",
  "avez-vous déjà","quand il s'agit","à l'heure actuelle","imaginez"];
const COPULAS = new Set(["is","are","was","were","means","refers","equals","describes","defines",
  "ist","sind","war","waren","bedeutet","bezeichnet","heißt",
  "est","sont","était","signifie","désigne","représente"]);
const Q_WORDS = new Set([
  "what","how","why","when","where","who","which","whose","can","does","do","is","are","should","will",
  "was","wie","warum","wann","wo","wer","welche","welcher","welches","kann","ist","sind","soll","sollte",
  "que","qu'est","comment","pourquoi","quand","où","qui","quel","quelle","quels","quelles","est-ce","peut","doit"]);
const Q_STOP = new Set([
  "what","how","why","when","where","who","which","the","a","an","of","to","is","are","do","does","and","or","for","in","on","my","your","this","that","with",
  "was","wie","warum","wann","wo","wer","welche","der","die","das","ein","eine","und","oder","für","mit","mein","dein",
  "que","qu","comment","pourquoi","quand","où","qui","quel","le","la","les","un","une","de","des","et","ou","pour","avec","mon","ton"]);

const wordsIn = (s) => (String(s).match(/[\p{L}\p{N}][\p{L}\p{N}'’\-]*/gu) || []);
const isListItem = (l) => /^\s*(?:[-*•–—]|\d+[.)]|[a-z][.)])\s+/i.test(l);
const stripMarks = (l) => l.replace(/^#{1,6}\s*/, "").replace(/^\s*[-*•–—]\s+/, "")
  .replace(/^\s*\d+[.)]\s+/, "").replace(/^\s*[a-z][.)]\s+/i, "").replace(/^>+\s*/, "")
  .replace(/[*_`#]+/g, "").trim();
const clamp01 = (n) => Math.max(0, Math.min(1, n));
const firstWordLower = (s) => { const m = String(s).match(/[\p{L}\p{N}][\p{L}\p{N}'’\-]*/u); return m ? m[0].toLowerCase() : ""; };

function isHeadingLine(line) {
  const t = line.trim();
  if (!t) return false;
  if (/^#{1,6}\s+/.test(t) || /^<h[1-6][\s>]/i.test(t)) return true;
  if (isListItem(t)) return false;
  const clean = stripMarks(t);
  if (!clean) return false;
  const wc = wordsIn(clean).length;
  if (/[.,;]$/.test(clean)) return false;
  if (clean.length > 70 || wc > 10 || wc === 0) return false;
  if (/^["'(«]/.test(clean)) return false;
  return true; // trailing [:?] → true; else soft heading (quirk 4)
}
function isQuestionLine(line) {
  const clean = stripMarks(line);
  if (!clean || clean.length > 120) return false;
  if (/\?\s*$/.test(clean)) return true;
  if (Q_WORDS.has(firstWordLower(clean)) && wordsIn(clean).length <= 12) return true;
  return /^que?st?ions?\b|^faq\b|^häufige fragen|^questions fréquentes/i.test(clean);
}
function analyzeStructure(text) {
  const lines = text.split(/\r?\n/);
  const headings = [], questionHeadings = [], paragraphs = [];
  let listItems = 0, hasTable = false, buf = [];
  const flush = () => { const p = buf.join(" ").trim(); if (p) paragraphs.push(p); buf = []; };
  for (const raw of lines) {
    const line = raw.replace(/\s+$/, "");
    if (!line.trim()) { flush(); continue; }
    if (/\|.*\|/.test(line) || /\t.*\t/.test(line)) hasTable = true;
    if (isHeadingLine(line)) {
      flush(); const clean = stripMarks(line); headings.push(clean);
      if (isQuestionLine(line)) questionHeadings.push(clean);
      continue;
    }
    if (isListItem(line)) { listItems++; buf.push(stripMarks(line)); continue; }
    if (isQuestionLine(line) && wordsIn(line).length <= 14) questionHeadings.push(stripMarks(line));
    buf.push(line.trim());
  }
  flush();
  return { headings, questionHeadings, listItems, hasTable, paragraphs, lineCount: lines.length };
}
function splitSentences(text) { // quirk 1: headings land here too
  const out = [];
  for (const raw of text.split(/\r?\n/)) {
    const clean = stripMarks(raw);
    if (!clean) continue;
    for (let s of clean.split(/(?<=[.!?])\s+/)) { s = s.trim(); if (s && wordsIn(s).length >= 2) out.push(s); }
  }
  return out;
}
function countSyllables(word) {
  word = word.toLowerCase().replace(/[^a-z]/g, "");
  if (!word) return 0;
  if (word.length <= 3) return 1;
  word = word.replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/, "").replace(/^y/, "");
  const m = word.match(/[aeiouy]{1,2}/g);
  return m ? m.length : 1;
}
function scoreContent(text, targetQ, lang) {
  const words = wordsIn(text), totalWords = words.length;
  const struct = analyzeStructure(text), sentences = splitSentences(text);
  const sc = Math.max(1, sentences.length);

  // ---- answerFirst ----
  const firstChunkCount = Math.max(20, Math.round(totalWords * 0.3));
  const firstChunkText = words.slice(0, firstChunkCount).join(" ").toLowerCase();
  const firstPara = struct.paragraphs[0] || "", firstParaWords = wordsIn(firstPara).length;
  const firstSentence = sentences[0] || "", firstSentWords = wordsIn(firstSentence).length;
  let af = 0.4;
  if (firstParaWords > 0 && firstParaWords <= 45) af += 0.2;
  else if (firstParaWords <= 80) af += 0.08;   // quirk 5: empty para lands here
  else if (firstParaWords > 140) af -= 0.2;    // quirk 6: 81–140 is a no-op
  if (firstSentWords >= 4 && firstSentWords <= 28 && !/\?\s*$/.test(firstSentence)) af += 0.15;
  const introLC = firstPara.slice(0, 60).toLowerCase();
  if (FILLER_INTROS.some((f) => introLC.startsWith(f) || introLC.includes(" " + f))) af -= 0.28;
  let qOverlap = -1;
  if (targetQ) {
    const qk = [...new Set(wordsIn(targetQ).map((w) => w.toLowerCase()).filter((w) => w.length >= 4 && !Q_STOP.has(w)))];
    if (qk.length) { qOverlap = qk.filter((w) => firstChunkText.includes(w)).length / qk.length; af += qOverlap * 0.35 - 0.1; }
  }
  const answerFirst = clamp01(af);

  // ---- qa ----
  const qCount = new Set(struct.questionHeadings.map((q) => q.toLowerCase())).size;
  let qa = qCount >= 3 ? 1.0 : qCount === 2 ? 0.75 : qCount === 1 ? 0.5 : 0.15;
  if (qCount === 0 && totalWords > 500) qa = 0.1;

  // ---- extractable ----
  let depOpeners = 0, standalone = 0;
  for (const s of sentences) {
    const wc = wordsIn(s).length, dep = DEP_OPENERS.has(firstWordLower(s));
    if (dep) depOpeners++;
    if (!dep && wc >= 6 && wc <= 32) standalone++;
  }
  const extractable = clamp01(0.2 + standalone / sc - 0.6 * (depOpeners / sc));

  // ---- data ---- (quirk 2: `b= ` typo · quirk 3: year branch unreachable)
  const dataMentions = (text.match(/(?<![\p{L}])\d[\d.,]*\s?(?:%|percent|prozent|pour\s?cent)|[$€£¥]\s?\d|\d[\d.,]*\s?(?:x|×|k|m|bn|b= )|\b\d{2,}(?:[.,]\d+)?\b|\b(?:19|20)\d{2}\b/giu) || []).length;
  const per100 = dataMentions / Math.max(1, totalWords / 100);
  const data = clamp01(0.1 + (per100 / 3) * 0.9);

  // ---- scan ----
  const wall = struct.lineCount <= 2 && struct.paragraphs.length <= 1;
  const hScore = clamp01(struct.headings.length / Math.max(1, Math.round(totalWords / 220)));
  const avgParaWords = struct.paragraphs.length
    ? struct.paragraphs.reduce((a, p) => a + wordsIn(p).length, 0) / struct.paragraphs.length : totalWords;
  const paraScore = avgParaWords <= 90 ? 1 : avgParaWords <= 150 ? 0.5 : 0.15;
  let scan = clamp01(0.5 * hScore + (struct.listItems > 0 || struct.hasTable ? 0.25 : 0) + 0.25 * paraScore);
  if (wall) scan = Math.min(scan, 0.2);

  // ---- read ----
  let read, readMethod; const asl = totalWords / sc;
  if (lang === "en") {
    readMethod = "flesch";
    const syll = words.reduce((a, w) => a + countSyllables(w), 0);
    read = clamp01((206.835 - 1.015 * asl - 84.6 * (syll / Math.max(1, totalWords)) - 20) / 45);
  } else {
    readMethod = "length";
    const awl = words.reduce((a, w) => a + w.length, 0) / Math.max(1, totalWords);
    read = clamp01(0.6 * clamp01((30 - asl) / 16) + 0.4 * clamp01((8 - awl) / 3));
  }

  // ---- direct ----
  let shortDecl = 0, defCount = 0;
  for (const s of sentences) {
    const w = wordsIn(s), wc = w.length;
    if (!/\?\s*$/.test(s) && !DEP_OPENERS.has(firstWordLower(s)) && wc >= 4 && wc <= 22) shortDecl++;
    if (w.slice(0, 6).map((x) => x.toLowerCase()).some((x) => COPULAS.has(x))) defCount++;
  }
  const direct = clamp01((shortDecl / sc) * 1.25 + (defCount > 0 ? 0.12 : 0));

  const subs = { answerFirst, qa, extractable, data, scan, read, direct };
  let overall = 0;
  for (const f of FACTORS) overall += subs[f.key] * f.weight;
  return { overall: Math.round(overall), subs, readMethod,
    meta: { totalWords, sentences: sentences.length, qCount, headings: struct.headings.length,
            listItems: struct.listItems, dataMentions, hasTargetQ: !!targetQ, qOverlap, targetQ } };
}
const statusOf = (v) => (v >= 0.7 ? "pass" : v >= 0.45 ? "warn" : "fail");
const FIX = {
  answerFirst: ["Lead with the answer", "Open with a single, direct sentence that answers the main question — before any background or story. Put the payoff in the first 1–2 sentences."],
  qa: ["Add Q&A / FAQ structure", "Turn key sections into question-style headings (e.g. “How does X work?”) with a clean, self-contained answer right underneath. Aim for at least 3 real questions."],
  extractable: ["Make passages self-contained", "Rewrite sentences that start with “This”, “That”, “It” or “However” so each stands on its own. An engine quotes one sentence — it should make sense alone."],
  data: ["Add concrete data", "Back your main claims with specific numbers, stats, dates or amounts. Even one or two figures per section make content far more quotable."],
  scan: ["Break it up to scan", "Add descriptive headings every few paragraphs, split walls of text, and use bullet lists or a table where it fits. Short paragraphs beat one long block."],
  read: ["Tighten the writing", "Shorten long sentences and swap dense wording for plain language. One idea per sentence reads more clearly — and lifts more cleanly."],
  direct: ["Add direct-answer sentences", "Include short declarative sentences an engine can quote verbatim — e.g. “X is …”, “The best way to … is …”. Keep them under ~20 words."],
};

const text = fs.readFileSync(process.argv[2], "utf8");
const targetQ = process.argv[3] || "", lang = process.argv[4] || "en";
const wc = wordsIn(text).length;
if (wc < MIN_WORDS) {
  console.log(JSON.stringify({ tooShort: true, words: wc, short_msg: "Too short to grade reliably.",
    short_sub: `You pasted ${wc} words. Paste at least ~40 words (a few real paragraphs) for a meaningful score.` }, null, 2));
  process.exit(0);
}
const r = scoreContent(text, targetQ, lang);
const verdict = r.overall >= 75 ? "Likely to be cited" : r.overall >= 50 ? "Needs work" : "AI will probably skip this";
const fixes = FACTORS.filter((f) => statusOf(r.subs[f.key]) !== "pass").map((f) => {
  let [title, body] = FIX[f.key];
  if (f.key === "answerFirst" && targetQ)
    body = `Add a one-sentence direct answer to **“${targetQ}”** as your opening line, before any background — that's the sentence an AI will lift.`;
  return { factor: f.key, title, text: body, priority: f.weight * (1 - r.subs[f.key]) };
}).sort((a, b) => b.priority - a.priority).slice(0, 6);
console.log(JSON.stringify({ ...r, verdict,
  statuses: Object.fromEntries(Object.entries(r.subs).map(([k, v]) => [k, statusOf(v)])),
  per100: Object.fromEntries(Object.entries(r.subs).map(([k, v]) => [k, Math.round(v * 100)])),
  fixes }, null, 2));
```

## Reading the output

- `tooShort: true` → print `short_msg` + `short_sub` verbatim and **stop**. No score, no estimate.
- `per100[factor]` is what the web tool displays (`Math.round(sub*100) + " / 100"`).
- `statuses` → `pass` ✓ / `warn` ! / `fail` ✕ (`≥0.7` / `≥0.45` / else).
- `fixes` is already priority-sorted and capped at 6. Print in that order; the cap is deliberate.
- `fixes: []` → the web tool says: "Nice — no major gaps. Your content already hits the structural factors AI engines favour…"
- Disclaimer the web tool shows with every result: "This is a heuristic estimate of how citable your content is, based on the structural factors AI engines favour — not a guarantee of citation. Same text, same score."

## When this guidance changes

Re-verify if `https://cite.seoryon.com/app.js` ships new weights, a new factor, a changed `MIN_WORDS`, or fixes any documented quirk — at that point this port drifts and parity breaks. Diff the deployed `FACTORS` array and the `data` regex first; that is where a change surfaces soonest. If the web tool corrects `b= ` → `b`, correct it here in the same commit and note the score shift in SKILL.md `## Known quirks`.

Verified by differential fuzzing against the deployed `scoreContent` (20,000 random inputs spanning
headings, lists, tables, questions, numerics, DE/FR tokens, with and without a target question, all
three language modes): **0 mismatches** on `overall`, all 7 sub-scores, `readMethod` and `meta`.
Re-run that harness after any edit — this file is a parity artifact, not prose, and its length is
transcription safety, not padding.

Last verified: 2026-07-16
