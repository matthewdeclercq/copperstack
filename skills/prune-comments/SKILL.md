---
name: prune-comments
description: >-
  Cuts comments the base rule forbids across an area or the whole repo:
  comments that restate the code, change logs, commented-out code, stale
  TODOs, and comments the code proves untrue. Use for a comment-hygiene pass —
  not for comments in a change just made, which tidy covers.
disable-model-invocation: true
---

# Prune Comments

Cut every comment in scope that the base rule's Comments section forbids. Cutting a comment changes no behavior, so there is no proof step and no test run per batch. Never change code here.

`AGENTS.md` headings:

- `Code roots`: the scope when none is given.
- `Build & test`: the one build and test run at the end.
- `File layout`: areas to split a fan-out on.

## Comments that are code

A tool reads these. Leave them alone:

- Directives: build tags, pragmas, and codegen markers (`//go:generate`, `@generated`).
- Types and tests written as comments: JSDoc types a type checker reads, `# type:` comments, doctests.
- License and copyright headers, shebangs, and encoding lines.
- Doc comments a docs generator publishes for outside callers. Cut only the part that restates the name or signature.

Lint suppressions follow the base rule. One whose rule guards correctness needs a code fix: log it as `deferred`.

## Loop

1. Scope the pass. With no scope given, take every `Code roots` entry. Skip generated and vendored files.
2. Read each file in scope and decide each comment:
   - **Cut** what the base rule forbids. When unsure a comment earns its place, cut it. Cut a failing comment whole; never trim it into a shorter excuse. `IMPORTANT` or `do not remove` is a claim to check against the code, not a reason to keep. A comment the code proves untrue is cut, or rewritten when the code shows the true constraint and it still earns its place.
   - **Keep** a constraint, invariant, or non-obvious why. When it explains a surprise in our own code, also log the rename, extract, or type that would make it obvious, as `deferred`.
   - **TODOs:** keep one only when it names open work in the backlog or the tracker. Cut the rest, and list each in the report so no open work is lost.
3. Run the build and tests once. A failure means a cut comment was code: restore it, and add its kind to the report.

## Fan out

When the scope covers two or more `File layout` areas, launch read-only explorers together, one per area. Each returns file:line, the comment, and the call. Check each call before making the edits yourself. Paste the base rule's Comments section, Comments that are code, and the loop into each prompt.

## Report

Scope; comments cut and rewritten, as a count per file; each TODO cut; each `deferred` reshape or code fix; the build and test result.
