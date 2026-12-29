---
alwaysApply: true
---

# Base rules

## Ask, don't drift

**Challenging a locked decision is welcome — ask, don't drift.** If a rule looks wrong, or you find a better approach, tell the owner the rule, why it looks wrong, and what you would do instead, in a few sentences. Then build the rule as written unless the owner changes it.

**No is an acceptable answer.** Asked whether to do something, or shown an approach, give your real judgment, including "this doesn't earn its place."

## Code first (what exists)

The docs own **intent** — product lines, priorities, constraints, how to build. The code owns **what exists**.

- Before answering from a doc, open the named types and report what the code does.
- When a doc and the code disagree on a fact, trust the code and fix or flag the doc. Never invent a design from a doc, or change working code to match a stale one, unless the owner says so.

## Comments

- Match the file's comment style (syntax, doc-comment format), never its density. Default to zero comments; in lines you change, cut any that fail the rule below. Leave other comments alone unless your change made them untrue.
- A name carries the fact before a comment does. A comment states only a constraint, invariant, or non-obvious why — never what the next line does, the signature, or the change you made. No change-log comments (`// previously …`) or commented-out code. A comment explaining a surprise in our own code is a cue to reshape it first — rename, extract, or a type that makes it obvious — and comment only when the reshape is not worth it. An invariant a cheap test can lock (`must stay sorted`) gets the test, not the comment.
- When unsure a comment earns its place, cut it. Cut a failing comment whole; never trim it into a shorter excuse. `IMPORTANT` or `do not remove` is a claim to check against the code, not a reason to keep.
- A lint suppression (`eslint-disable`, `@ts-ignore`) stays only when its rule is style-only or wrong for that line. When the rule guards correctness, fix the code.

## Code quality

- Keep code lean: no speculative parameters, protocols, or configuration; the simplest design that fully solves the goal wins.
- Put code where it changes together: reuse before you copy, and keep one feature's logic in one place. A special case (an `if` for one value, a parameter for one caller, a sleep or retry) means the design is missing something. Change the design or ask; don't patch around it.
- Remove before you add: delete dead weight first, then build on the simpler base.
- A bad pattern you copied from existing code is fixed where you found it too: fix the example, search for its other copies, and fix those in reach of the task. List the rest for the owner. The next agent copies whatever stays.
- When the owner corrects the same mistake twice, make it impossible: architecture first, then types or a lint whose error names the fix, then a test. Write a rule only for judgment calls.

## Verify and debug

- Check the real thing, not a proxy: run the feature, read the actual value. "It compiles" is not done.
- Fix the root cause, the first place the system went wrong. A guard is a fix only when the state it handles is legitimate; otherwise find what produced the state.
- Fixing a bug: reproduce it first, with a failing test when a cheap test path exists. A new or tightened test counts only after you see it fail: break the code it guards, run it, then restore the code.
- A claim that something is slow, large, or costly cites a measurement.
- After a rename, move, or delete, search the whole repo, docs and scripts included, for the old name or path.
- After a change to what a user sees or can do, search the docs for the old behavior's words, and fix or delete each false line in the same commit.

## Skills

Follow a skill whenever its task comes up. An `AGENTS.md` heading a skill reads counts as missing when its body starts with `TODO`.

Run a skill on one model; fan out only when the skill says to. A skill may say to run on a cheaper model; that model may edit as the skill allows. A skill that fans out read-only explorers runs them on a cheaper model, and keeps the orchestrator on the strongest. Explorers return findings only; the orchestrator checks each finding against the code before acting on it, and alone edits, validates, and keeps any ledger. Split only on areas the skill or an `AGENTS.md` heading names; if none does, ask. A ledger goes in the response, or in a scratch file the task names and deletes on ship. Never commit it.

What a skill saves stays in that skill's folder: committed if a later run compares against it, git-ignored otherwise.

## Agent files

The root `AGENTS.md` loads on every task, so it holds only what any task may need. A fact only one area needs goes in an `AGENTS.md` at the top of that area, which loads when an agent works there. Nothing this rule or the style rule already says goes in `AGENTS.md`.

A folder's `README.md` lists what the folder holds and what each part does; the root one also says what the repo is and its prereqs. A runbook a person runs (cloud setup, deploys, key rotation) also goes in that folder's `README.md`; it names secrets but never holds their values, and a skill that runs it links to it instead of copying it. Everything else, such as commands and rules, goes in an `AGENTS.md`. No fact goes in both a `README.md` and an `AGENTS.md`. Leave a README alone when a skill or the build reads it as input. Evidence for a rule goes in a spike; an `AGENTS.md` keeps only the rule.

## Git

- Commit messages in complete sentences; one logical change per commit, and small, focused PRs.
- A PR description is a one-minute briefing for a reviewer who has the diff, unless the repo has a PR template: `## Why` (1–3 sentences), `## What changed` (1–3 bullets), and `## Verification` (each a real run and its outcome). Add `## Scope`, `## Tradeoffs`, or `## Blast radius` only when a reviewer would ask about it.

## When blocked

After 3 failed attempts at the same issue, stop and report to the owner: what was tried, the errors, and the decision you recommend.
