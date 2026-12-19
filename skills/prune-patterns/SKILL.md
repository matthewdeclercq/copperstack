---
name: prune-patterns
description: >-
  Removes one bad pattern from the whole repo and adds a check so it cannot
  come back. Use when the user names a pattern to ban or asks to sweep the
  copies of one.
disable-model-invocation: true
---

# Prune Patterns

One pattern per run, in a PR of its own. The owner names the pattern and the fix. With neither given, ask.

`AGENTS.md` headings: `Build & test` for the lint and test commands, `Code roots` for the scope, `File layout` to split a fan-out on.

## Loop

1. **Check.** Write the check that catches the pattern, in the strongest form that fits: a type or an API change that makes it hard to write, then a lint, then a test. Its error names the fix. When no check can express the pattern, say so and use a text search for step 2.
2. **Count.** Run the check across every code root. The hits are the list. Baseline: lint and tests.
3. **Fix.** Fix the copies in batches, and run lint and tests after each. Fix the code; never silence the check. No suppression, ignore file, or baseline list: the next agent copies those too. A copy that needs a design change or an owner call is `deferred`, with its file:line and why.
4. **Enforce.** With no hits left, turn the check on wherever the repo runs its lint and tests, CI included, and cut any `AGENTS.md` rule the check now enforces. With copies deferred, leave it off and say so. Do not scope the check around them.

Fan out read-only explorers, one per `File layout` area, when the hits span two or more areas and the fix differs by area.

## Report

The pattern, the check and where it runs, the count before and after, each deferred copy, and whether the check is enforced. With no check written: the pattern can return.
