---
tags:
  - lotmcraft
  - decision
date: 2026-10-12
status: accepted
---

# ADR-0002: Token-efficient routing

**Decision:** The main session does small and medium work itself: a few known files, tweaks, visible bug fixes, and questions one `graphify`/`LSP` query answers. Agents are used only when isolation, a cheaper model, or independence pays for their start-up cost.
- Lookups run the investigator on Haiku.
- The Fable reviewer runs only for cross-cutting or risky changes: the cast framework, networking, tags and cleanup, entity base classes, many files, or anything multiplayer-sensitive.

**Why:** In the 2026-10-12 tests each agent used 120k–160k tokens, because it re-reads CLAUDE.md, its skills and its files from scratch. The original "agents do all the work" rule made small tasks cost several times more than doing them directly. The maintainer asked for cheaper defaults.

**Supersedes:** the "Work directly only when trivial" rule in [[ADR-0001 Agent team and shared memory]].

**Revisit:** after a few real tasks, check `/session-report` per agent.
