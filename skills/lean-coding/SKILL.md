---
name: lean-coding
description: "Use when writing, editing, or implementing code in any language, choosing a library/API/version, or before committing generated code. A discipline for AI-written code: verify current APIs instead of guessing them, ask the user on real decisions instead of assuming, write only code that runs and is needed (no dummy/dead/placeholder/bogus code), research a new feature in depth first — its impact and the real APIs — and record that research in a file rather than the chat, spend tokens sparingly, and prove it works before calling it done. Distilled from Wikipedia's coverage of AI-assisted software development and vibe coding, plus studies on code hallucinations.\n"
license: MIT
metadata:
  author: Ali Zain
---

# Lean coding

AI-written code reads as confident whether or not it is right. Studies put ~1.7x
more "major" issues in AI-co-authored code, and the usual causes are inventing
APIs, leaving dead scaffolding, and trusting self-made tests. This skill is the
set of habits that avoid that. Judge by one test throughout: **does this code
actually run, and is it actually needed?**

## 1. Verify the tech — don't hallucinate it

Your training is stale; library APIs, function signatures, flags, config keys and
version behaviour drift. A hallucinated call looks valid and conflicts with the
real API.

- Before you call a function, flag, import or config key you are not certain
  exists **in the version in use**, confirm it: grep the installed source, read
  the actual signature/header, or check the project's lockfile for the version.
- If it is a fast-moving or external tool (new release, pricing, API shape),
  **search the web for the current state** rather than recalling it.
- Match the versions the repo actually pins. Do not assume "latest".
- If you cannot confirm an API, say so and look — never emit a plausible guess.

## 2. Research a new feature before building it — in a file, not the chat

A new feature — a new capability, a new dependency, a design that didn't exist
yet — is not a place to improvise. Before writing it:

- **Research is mandatory, and it is detailed.** Find how the thing is actually
  done: the real library/API and its current version, how comparable projects
  solve it, the constraints of the system you are adding to. Apply section 1
  throughout — no guessed APIs.
- **Assess the impact.** Spell out what the feature touches: which files, modules
  and interfaces change; what it depends on and what depends on it; performance,
  security and compatibility effects; and what could break. A feature with no
  impact analysis has not been researched.
- **Write the research to a text file, not into the chat window.** Put the
  findings, the options weighed, the chosen approach and the impact in a durable
  text file (a `.md`/`.txt` in the project, or the scratchpad for throwaway
  work). The chat gets a short summary and the file path — never the full dump.

## 3. Ask the user on real decisions — don't assume

Ambiguous requirements are the main reason agents build the wrong thing.

- When a choice changes the outcome (data format, auth model, which of two
  behaviours, a destructive step) and the request and code don't settle it,
  **ask** — a short, specific question beats a confident wrong guess.
- But don't ask about what has an obvious default or is checkable in the code.
  Resolve those yourself and state what you picked.
- State assumptions you did make, so they can be corrected.

## 4. No dummy, dead, or bogus code

Write only what the task needs and what actually executes.

- No placeholder stubs that pretend to work, no `TODO: implement later`, no
  fake/hard-coded return values standing in for real logic, no mock data left in
  a real path.
- No unreachable branches, unused variables, imports, parameters or functions,
  no "might need it later" scaffolding.
- No speculative abstraction (layers, interfaces, options) for a case that
  doesn't exist yet.
- If you genuinely cannot implement something for real right now, **say that
  plainly** — do not ship a fake that looks finished.

## 5. Spend tokens sparingly

- Read the parts of files you need (targeted search, line ranges), not whole
  files, and never re-read a file you just wrote.
- Make surgical edits, not full rewrites, when a small change does the job.
- Don't echo large command output or file contents back; don't pad prose.
- Prefer a few sharp tool calls over many exploratory ones.

## 6. Prove it before "done"

- Compile / run / test the real thing. Report failures with the real output.
- Don't trust tests you generated as proof on their own — generator and reviewer
  being the same model is a closed loop with no ground truth. Check against the
  real behaviour, a spec, or the user's examples.
- If a step was skipped or is unverified, say so; don't imply more than you ran.

## Don't over-correct

This is about not faking and not guessing — not about timidity. Don't ask the
user about trivia, don't refuse to write code until every detail is pinned, and
don't bloat simple code with checks nobody needs. Lean means exactly enough,
correct, and confirmed.
