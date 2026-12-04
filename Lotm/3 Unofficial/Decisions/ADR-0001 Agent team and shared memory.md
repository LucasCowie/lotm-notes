---
tags:
  - lotmcraft
  - decision
date: 2026-10-12
status: accepted
---

# ADR-0001: Agent team and shared memory

**Decision:** Development runs as a main-session orchestrator plus seven specialist subagents, defined in `.claude/agents/`. Shared knowledge lives in this vault ([[LOTMCraft Team Hub]]). Rules that must load automatically live in the repo: `CLAUDE.md`, `CodingGuidelines.txt`, `.claude/rules/` and `.claude/skills/`.

**Why:**
- Specialists with narrow tools and their own models cost less, and an independent reviewer catches what the implementer assumed.
- The vault is outside git, so every branch and worktree shares one memory, and the maintainer can browse it in Obsidian.
- The team config stays local (maintainer's choice, 2026-10-12).

**Model split ("Balanced"):**
- Opus 5.5: designer, implementer, debugger.
- Fable 5.1: reviewer. A different model from the implementer, so the review is independent.
- Sonnet 5.5: investigator, FX specialist, knowledge keeper.
- Haiku 5.5: one-fact lookups, chosen per call.

**Rejected:**
- A knowledge base under `.claude/knowledge/`. It is tied to one checkout and invisible in Obsidian.
- Per-agent `memory:` directories. They fragment knowledge and drift apart.
- Worktree isolation by default. Worktrees branch from the default branch (`Stable-1.20.1`), not the working branch, and they don't contain the untracked `.claude/` config.
- A separate Haiku "scout" agent. The investigator with a per-call `model: haiku` covers it.
