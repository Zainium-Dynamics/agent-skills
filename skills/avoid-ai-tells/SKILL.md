---
name: avoid-ai-tells
description: Use when writing or editing prose that people will read and that should sound human, not machine-made — forum and community posts, release notes and changelogs, announcements, website and marketing copy, docs, README files, emails, PR descriptions. Distilled from Wikipedia's "Signs of AI writing" (WP:AIWRITE). Apply it to catch and remove the patterns that make text read as AI-generated, while keeping the writing natural rather than stiff.
license: MIT
metadata:
  author: Ali Zain
---

# Writing that does not read as AI

These are **detection tells**, not style laws. Humans use many of them too. Judge by **density**: one flagged word is coincidence, a cluster is the giveaway. Do not mechanically find-and-replace — that just hides the tell and makes the prose worse. Write plainly and concretely, then scan the draft against the lists below and rewrite the clusters.

## How to apply
1. Write the draft normally, in your own voice.
2. Scan it against sections 1–4. Mark places where several tells cluster.
3. Rewrite those spots: plainer words, concrete facts, varied rhythm. Leave some unevenness — real writing is uneven.
4. Do not over-correct into something sanitized and flat. Natural beats clean.

## 1. Vocabulary that clusters in AI text
A dense cluster of these is one of the strongest tells. Prefer the plain word.

`additionally` (esp. starting a sentence), `align with`, `boasts` (use "has"), `bolstered`, `crucial`, `deep dive`, `delve`, `emphasizing`, `enduring`, `enhance`, `foster`/`fostering`, `garner`, `highlight` (as a verb), `interplay`, `intricate`/`intricacies`, `landscape` (abstract), `leverage`, `meticulous(ly)`, `multifaceted`, `pivotal`, `prioritize`, `quietly`, `robust`, `seamless(ly)`, `showcase`, `steady`, `tapestry` (abstract), `testament`, `underscore` (as a verb), `universally`, `valuable`, `vibrant`.

Plain swaps: has (not boasts), is (not serves as), use (not leverage), look at / close look (not deep dive), important (not crucial/pivotal), show (not showcase), smooth (not seamless).

## 2. Sentence patterns to avoid
- **Negative parallelism** — "not just X, it's Y", "not only X but also Y", "not X, but Y", "Y rather than X", "no …, no …, just …". Fix: state the point directly.
- **Rule of three** — "adjective, adjective, adjective" / "short phrase, short phrase, and short phrase" used to look thorough. Fix: lists of natural, varying length.
- **Trailing "-ing" tails that editorialize** — "…, highlighting its importance", "…, reflecting broader trends", "…, contributing to the field". Fix: stop at the fact.
- **Copula avoidance** — "serves as / functions as / stands as / represents a / marks a". Fix: "is", "has".
- Sentences that open with **"Additionally"**.
- **Uniform rhythm** — AI clusters sentences at a steady 8–20 words with heavy comma/period use. Mix short and long on purpose.

## 3. Structure and formatting
- Headings in **sentence case**, not Title Case.
- Do not overuse **bold** in running prose; do not fake bold with asterisks.
- Avoid stacks of "**Label:** text" bullet lists where plain sentences work. (A real changelog list is fine.)
- No emoji at the start of headings or list items.
- Straight quotes `" '`, not curly `" ' ' '`. Do not overuse spaced em dashes.
- Do not end with **"In summary / In conclusion / Overall"** restating what was already said. End on the last real point.
- Watch for stray Markdown in places that use other markup (`**`, `#`, `---`, `[text](url)`, triple backticks).

## 4. Tone and content
- **No significance/legacy puffery** — "a testament to", "plays a crucial/pivotal role", "marks a turning point", "evolving landscape", "stands as", "left an indelible mark", "underscores its importance". Give the concrete fact instead.
- **Name sources.** Avoid "industry reports", "observers have cited", "experts argue", "widely regarded/interpreted as", "several sources" when one is cited.
- **Cut hedging disclaimers** — "it's important to note", "it's worth noting", "based on available information", "while details are limited".
- **Swap generic positivity for the specific odd true detail.** AI turns "invented the first train-coupling device" into "a revolutionary titan of industry"; go the other way.
- Drop chatbot residue — "Certainly!", "I hope this helps", "Here is a …", "Would you like…", placeholder blanks like `[Your Name]`, and tracking tails like `utm_source=chatgpt.com`.

## Reality check
The source page is a field guide for *detectors*, and it says humans are poor at this and detectors are unreliable. So: do not treat the lists as a scoring rubric. The goal is prose that reads as a person wrote it — concrete, specific, a little uneven — not prose scrubbed free of every listed word.
