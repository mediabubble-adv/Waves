# Waves Intelligence, Brand & Growth

Start with [project status](docs/00_Project_Overview.md), [market research](docs/01_Market_Intelligence.md), [competitors](docs/02_Competitor_Database.md) and [open questions](docs/11_Open_Questions.md). See [docs/INDEX.md](docs/INDEX.md) for the complete documentation map.

This is the kickoff foundation and first public research batch, not a deployed website or running multi-agent system.

## Local commands
Python 3.10+, no third-party dependencies:
```powershell
python scripts/waves.py status
python scripts/waves.py check
python scripts/waves.py gate
```
`check` validates local structure and archived-note hashes, not research completeness. `gate` exits 1 while G1 is incomplete. Agent conversation commands are documented in specs/phase-1/commands.md; they are not registered Hermes commands.

## Layout
Numbered root files: shared project memory and core team docs (AGENTS.md, CLAUDE.md, README.md). docs/: numbered project documentation organized by phase and topic, plus requirements. specs/: traceability and workflows. agents/: local role drafts. skills/: Phase 1 skills to load explicitly. History/: dated, append-only evidence and handoffs. Knowledge/: validated insights only. apps/ and packages/: reserved future monorepo structure.

## Runtime
Hermes v0.23.5 and T3 v0.1.12 detected. Codex and Claude report signed-in sessions. Hermes lists existing running profiles but warns its managed install is out of sync with uv.lock. No existing profile was modified and no login was copied. T3 provider support, project profile deployment and filesystem isolation remain unverified.
