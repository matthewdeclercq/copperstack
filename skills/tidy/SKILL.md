---
name: tidy
description: After a task is done, check the work just finished for anything to clean up or simplify. Use when the user asks "anything to clean up?", "can we simplify this?", or types /tidy.
---

# Tidy

Judge only what this task changed and what it left behind, not the whole codebase.

1. Find the change: uncommitted edits and new files, plus the commits since this branch split from the default branch (`origin/HEAD`).
2. Look for:
   - Dead code: unused functions, parameters, or imports.
   - Orphans: code outside the change that it left with no caller or reader, such as a helper whose last caller it removed. Check `Proof traps` in `AGENTS.md` before cutting one.
   - Copies: for each function, type, or dependency the change adds, search the repo for one that already does the job, and use it.
   - Debris: debug prints, temp files, scratch scripts, TODOs added this session.
   - Anything the base rule's Comments and Code quality sections forbid.
   - Comments the change made untrue. Leave docs alone.
   - Tests this task added that overlap or check nothing real.
3. Do not flag what a pre-commit hook already enforces.
4. Fix everything you find without asking first. Never invent findings.
5. Run the build and the tests the change can reach.
6. Report what you fixed as a short list, most important first: one line each with the file, the line and the change. If nothing was worth changing, say so.
