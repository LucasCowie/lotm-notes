---
tags:
  - lotmcraft
  - hub
  - team-knowledge
---

# LOTMCraft Team Hub

Shared memory for the LOTMCraft agent team (the orchestrator session and its subagents). It lives in the vault instead of the repo, so every branch and worktree sees the same knowledge, and you can browse and edit it here.

Maintained by the `knowledge-keeper` agent. Any agent may **read** it; agents other than knowledge-keeper only write to `3 Unofficial/Specs/` and `3 Unofficial/Investigations/` when their brief says to.

## Notes

| Note | What it holds |
|---|---|
| [[LOTMCraft Architecture]] | Verified facts: ability lifecycle and cast framework, registration, tags, networking, FX, build/test |
| [[LOTMCraft Patterns]] | Verified implementations to copy, by ability shape |
| [[LOTMCraft Known Issues]] | Reproducible bugs, debt, branch drift, open questions |
| `3 Unofficial/Decisions/` | One note per decision (ADR), dated, with rejected alternatives |
| `3 Unofficial/Specs/` | Specs for features in flight (designer output). Delete it or fold it in once the feature ships |
| `3 Unofficial/Investigations/` | Investigator reports worth keeping for more than one task |

**Status (2026-10-15, `ability-rework` @ 1c7c053b):** all 14 pathways are on the cast framework.

Related: [[LOTMCraft Codebase Map]] (generated code graph), [[LOTM Wiki Map]] (canon), `Memory/` (saved graphify Q&A).

## Rules

1. **Verified only.** A fact goes in only if it is grounded in code (`path:line` or a symbol), a build or test result, official docs, or an explicit decision by the maintainer. An agent's suggestion is not verification. Note the date and the branch.
2. **One home per fact.** Conventions that must load automatically live in the repo (`CLAUDE.md`, `CodingGuidelines.txt`, `.claude/rules/`, `.claude/skills/`). This vault holds facts, patterns, decisions and issues. Link to the other home instead of copying.
3. **Code beats notes.** If the code disagrees with a note, the code wins. Fix the note and say so in your report.
4. **Branch-aware.** The repo has several long-lived branches (`ability-rework`, `Development-Neoforge-1.21.1`, `Stable-1.20.1`). Tag branch-specific facts with the branch.
