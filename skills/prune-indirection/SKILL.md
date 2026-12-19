---
name: prune-indirection
description: >-
  Collapses live code that has only one use: an interface with one
  implementation, a wrapper that only forwards, a parameter or config key with
  one value, a flag that is on everywhere. Use for a simplification pass —
  not for dead code, which prune-code covers.
disable-model-invocation: true
---

# Prune Indirection

Collapse indirection that serves one case, without changing behavior. The owner picks every cut: this code is live, so nothing here is removed on proof alone.

`AGENTS.md` headings: `Code roots` for the scope when none is given, `Proof traps` for uses a search misses, `Build & test` for the lint and test commands, `File layout` to split a fan-out on.

## Proof

A candidate is proven by a count of one, cited as file:line:

- An interface, protocol, or base type with one implementation.
- A function or type that only forwards to another.
- A parameter every caller passes the same value for, or a config key with the same value in every environment.
- A flag with one value everywhere. Code cannot show a rollout is over: the owner confirms it.

Keep it when the second use is real: a test double a kept test needs, a caller outside the repo, or a use `Proof traps` names.

## Loop

1. Scope the pass. Baseline: lint and tests, with each suite's test count.
2. Find candidates and list each with its count and evidence. No edits.
3. Ask the owner which to cut.
4. Collapse the picked ones in batches of 1–5: inline the one case and delete the layer. Run lint and tests after each batch. Every suite passes with its baseline count, less only the tests of a deleted layer.

A cut that needs a new design is `deferred`. No renames or reshapes beyond the collapse.

Fan out read-only explorers, one per `File layout` area, when the scope covers two or more. Paste the proof and the scope into each prompt.

## Report

Scope, candidates with their counts, what the owner picked, edits, validation, each `deferred`.
