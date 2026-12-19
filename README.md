# copperstack

Agents work blind when they can’t see what’s true. Plans get scattered, the docs and code disagree, and nobody remembers the why. Slop piles up over time, and agents get slower and make more mistakes.

Copperstack keeps order while your agents build. It gives every fact one home and keeps it current:

- **Single source of truth.** Architecture and, if you want them, a prioritized backlog, shipped work and decisions each live in their own doc, kept up to date by agents.
- **Docs match the code.** Preventing drift becomes a core part of the agents' responsibility.
- **Proven work.** Agents test the app like a user and clean up after themselves.

You make the product calls. Agents do the busywork.

New here? [Watch the slide deck](https://matthewdeclercq.github.io/copperstack/).

To get started, install the plugin and run `/bootstrap-repo`.

## Skills

Once per repo:

- [bootstrap-repo](skills/bootstrap-repo/SKILL.md) installs the [base rule](skills/bootstrap-repo/base.md) and [response style](skills/bootstrap-repo/style.md), folds every agent file into a lean root `AGENTS.md` and one per area, moves every skill into `.agents/skills/`, drafts the headings the skills read from the code, runs doc-steward for the doc map and the optional planning docs, and links it all for Claude Code, Grok Build, Cursor, or any mix.
- [bootstrap-verify](skills/bootstrap-verify/SKILL.md) writes the repo's verify skill and proves it once.
- [bootstrap-ui](skills/bootstrap-ui/SKILL.md) writes a UI conventions skill for each area with screens.

Day to day:

- [ship-it](skills/ship-it/SKILL.md) gets a change ready for a pull request in a fresh agent by running the five below, in this order, plus its own read of the diff for bugs after blast-radius.
- [tidy](skills/tidy/SKILL.md) cleans up the work just finished.
- [blast-radius](skills/blast-radius/SKILL.md) finds what a change could break and proves it is safe.
- [doc-steward](skills/doc-steward/SKILL.md) keeps the planning docs in shape.
- [doc-sync](skills/doc-sync/SKILL.md) fixes docs that no longer match the code.
- [commit-group](skills/commit-group/SKILL.md) turns a messy working tree into logical commits.

Now and then:

- [prune-code](skills/prune-code/SKILL.md) removes dead code after proof.
- [prune-tests](skills/prune-tests/SKILL.md) removes tests that no longer lock a live rule.
- [prune-comments](skills/prune-comments/SKILL.md) cuts comments that restate the code or are no longer true.
- [prune-indirection](skills/prune-indirection/SKILL.md) collapses live code that serves only one case, on the owner's pick.
- [prune-patterns](skills/prune-patterns/SKILL.md) removes one bad pattern everywhere and adds a check so it cannot come back.
- [maintain-verify](skills/maintain-verify/SKILL.md) updates the verify skill after the code changes.
