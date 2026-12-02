---
name: doc-steward
description: >-
  Structure and lifecycle rules for a repo's planning docs. Use whenever
  editing a doc the repo's doc map names, and when adding, prioritizing,
  picking up, or shipping a backlog feature, locking or amending a decision,
  answering a challenged decision, auditing doc structure, or making a code
  change that alters a module, edge, or flow the architecture doc draws. Also
  writes the doc map in a repo that has none.
---

# Doc Steward

How the planning docs fit together. The map, `doc-map.md` in `.agents/`, names the doc that owns each kind of fact. Read it before editing a doc it names, and before a code change that alters a module, edge, or flow the architecture doc draws. No map: run Bootstrap.

Below, "the decision doc", "the backlog doc", and so on mean the doc the map names for that role. Skip a rule, workflow, or audit check whose doc the map does not name.

The planning docs (backlog, shipped, decision, dropped-design) are optional. The map, the architecture doc, and the spikes folder are not.

## Bootstrap

Run when the user asks, when the map is missing, or when planning docs are on and it has no backlog or shipped row, or when the repo still has a goals doc. Keep a row that is already right unless the user asks for a change. Do not edit product code. Do not copy a map from another repo.

The map is a doc, not a skill: never put it in a skills folder.

**Learn.** Read `AGENTS.md`, the README, the docs they link, and any docs directory. Ask only which doc is the one home for a kind of fact you cannot place. Do not invent the doc list.

**Choose.** Keep the map's `Planning docs:` line when it has one, unless the user asks to change it. Otherwise planning docs are on when the repo already has a backlog, shipped, decision, or goals doc. When it has none, ask once whether to add them, and recommend off for a library, a small tool, or a repo whose work is tracked elsewhere. Write the answer under the table as `Planning docs: on` or `Planning docs: off`.

**Write.** One table: each row is one kind of fact and the path of the doc that owns it. No fact in two rows. Name the spikes folder, one write-up per spike (default `docs/spikes/`, created with the first spike). With planning docs on, also name the backlog and shipped docs. When one of these docs is missing, copy its template from beside this skill (`templates/backlog.md`, `templates/shipped.md`) beside the other planning docs, or into a docs directory when there are none. When the repo has no architecture doc, write one from `templates/architecture.md`: fill its `<...>` links from the map, dropping each link the map has no doc for, then draft from the code what the code shows, following rule 9: the system context, the modules diagram and layer table, one section and diagram per subsystem, persistence, and cross-cutting. Leave Principles and Technical decisions as `TODO`: those are the owner's calls (rule 10). In the report, propose 3–5 candidates for each from what the code shows, such as a pattern every module follows or a library or store the code settled on, each with its evidence, for the owner to approve. Write one into the doc only once the owner does. Never replace a doc that exists. Add a row for each of these the repo has: with planning docs on, the decision doc and the dropped-design doc; always, the architecture doc, a docs index, `AGENTS.md` (build and test, environment, hard constraints; an area's own facts in that area's `AGENTS.md`), each folder's `README.md` (runbooks a person runs), and the UI conventions skills, one per area with screens (reusable screen patterns, never screen inventories).

Under the table, with planning docs on: the feature ID scheme, a prefix and the next free number (default `F`, from 1).

**Gather**, with planning docs on. Open work listed outside the backlog, such as a README's known gaps, open items, or not-included list, moves into the backlog as `P3` rows with new IDs (rule 3). List them in the report so the owner can set priorities. Leave a one-line link where the list was. An item that says the product never does something is a decision, not open work: leave it and name it in the report.

**Fold goals.** Copperstack no longer keeps a goals doc. When the repo has one, move into each open goal's backlog rows any acceptance fact its command block holds that the rows lack. Rename the backlog's `Status` column to `Priority`: rows a goal queued (`Open`) become `P1`, `Later` rows `P2`. Delete the goals doc, its map row, and any goal command block limit line, and point every link to it at the backlog. Name in the report what moved, so the owner can adjust priorities.

**Prove.** Every home path exists. No skills folder holds the map. Every type and path a drafted architecture doc names exists in the code. No doc restates a fact another doc owns.

## Rules

1. **One home per fact.** Elsewhere, in any doc, skill, `AGENTS.md`, or code comment, leave the fact out unless a reader there needs it to act; then link, never copy. A copy "so it is not missed" drifts. A spike write-up is evidence: its verdict is not a copy of the row it settled.
2. **Precedence:** the decision doc, then the backlog and shipped docs, then the architecture doc. Fix the losing doc; never leave a contradiction. `AGENTS.md` and the UI skills sit outside this chain.
3. **Stable feature IDs.** Never renumbered or reused. Issuing one takes the next number in the map and advances it. Each ID lives in exactly one of the backlog or shipped doc, and other docs refer to features by ID. A feature the owner drops is deleted with every reference to its ID; git history keeps it.
4. **Backlog is inventory, not a license.** Being there means not built yet. Each row has a priority: `P1` build next, `P2` soon, `P3` someday. Only the owner sets or changes one; an agent adding a row proposes one and asks. Keep `P1` to about five rows. Build only the rows the owner picks: priority guides what to suggest, never permission to start.
5. **Shipped is a list.** ID, name, one or two lines on what it does, and any guardrail no other doc holds. Being there is the status. Detail belongs to the code and its tests.
6. **Acceptance is done.** A backlog row's acceptance criteria are its definition of done, and live only there. The plan made with the owner before a build is scratch: it never goes in a doc.
7. **What the decision doc admits.** A row binds what the product does or never does, names what was refused, and rests on evidence, safety, law, or a failed design. When in doubt, do not lock. Title sections by product rule, not feature. Never in the decision doc:
   - **Status:** shipped or done marks, priorities, ID pass-lists, key-file tables.
   - **Build scoping:** "out of scope for this build", deferred notes. That is a backlog row's acceptance criteria.
   - **Ledgers:** lists of the features a row came from, sections named after features, "(amended <date>)" markers.
   - **Supersession stories:** keep only the surviving imperative ("do not reintroduce X").
   - **Process:** belongs in `AGENTS.md` or a skill.
   - **Chrome:** layout, order, colours. Reusable on a new screen goes in that area's UI skill; otherwise the code.
   - **Tuning:** timers, caps, file and type names.
   - **Catalogs:** toggle, column, and preset lists. Defaults go in acceptance criteria.
   - **Code shape:** `AGENTS.md` or the architecture doc.
8. **The dropped-design doc holds dropped designs only.** A design an agent might rebuild gets one entry when it dies; the decision row that replaced it keeps only the surviving imperative. Never a shipped feature, a backlog row, or an unlocked decision: unlocking deletes the row, and git history covers it.
9. **The architecture doc is a map, not a tour.** Its shape is the template's: a header that links the other docs and says the code wins, numbered principles, a system context diagram, a modules diagram with a layer table, one section per subsystem, persistence, cross-cutting, and the technical decisions table. Each subsystem gets one diagram, a few lines or bullets under it, and a pointer to its product rules. A new subsystem gets a diagram; a type never gets its own. Diagrams are Mermaid. A node names a real type or path and its job. A sequence diagram only where order matters.

   A module, adapter, store, or runtime pattern is missing only when it changes how the parts connect. When a module, edge, or type a diagram shows changes, update the diagram in the same edit. Never turn a diagram into a type catalog or redraw one whose facts still hold. A product rule there is a bug: replace it with a pointer.
10. **Technical decision rows record the owner's calls.** Their table lives at the end of the architecture doc unless the map names another home. A change that lands a new library, module cut, or runtime pattern adds its row in the same change: why, and what was refused, from the owner's call, the settling spike, or the landing commit. Never invent a call. Never reverse or reword a settled row without the owner.
11. **Size budgets for new writing.** Decision cells about 40 words or fewer. Backlog feature cells one line; acceptance cells only the checks that prove it done. UI skill table cells: one clause. Do not rewrite existing rows to fit unless the owner asks.

## Workflows

- **Add a feature:** issue an ID (rule 3), add its row under its epic with acceptance criteria, and ask the owner its priority (rule 4).
- **Reprioritize:** the `Priority` cells only, on the owner's call. Any other file that needs an edit is breaking rule 1: make it a pointer.
- **Pick up a feature:** read its rows and the code they touch, and ask the owner each product call the rows leave open that would change what gets built. Record each answer in the row's acceptance criteria. Lock a decision only if it passes rule 7; most features lock nothing.
- **Lock or amend a decision:** the row passes rule 7 and names what was refused. Update the affected acceptance criteria in the backlog, the one restatement allowed; the decision doc wins.
- **Answer a challenged decision:** "change it" amends or deletes the row. "Unlock" deletes it, with no dropped-design entry. "No" adds one clause naming what was rejected and why, so it is not argued again.
- **Ship a feature:**
  1. Move its rows from the backlog to the same epic in the shipped doc, each cut to one or two lines: a guardrail only when no decision row holds it, and no type names, measurements, or build story. Move epic prose that now describes shipped behaviour, cut the same way.
  2. In the decision doc, move any note that would bring back a dead approach to the dropped-design doc as one entry, and strip build bookkeeping from every row the feature touched (rule 7).
  3. Search for its ID: no doc may still list it as unbuilt.
- **Audit:**
  - No goals doc: if the repo has one, run Bootstrap's Fold goals.
  - Every backlog row has a priority of `P1`, `P2`, or `P3`. Report, without changing it, a `P1` of more than about five rows.
  - No priority lists or definition-of-done copies outside the backlog.
  - One home per fact: where a doc restates a fact the map gives to another doc, replace it with a pointer. If the map names no owner for a fact, ask.
  - In the decision doc, search for `shipped`, `Done`, `Out of this`, and `Superseded`. Each hit is bookkeeping to strip unless it is a product rule. Every row names a refused path. Directions to the UI still match the app.
  - In the architecture doc, no product rule is restated.
