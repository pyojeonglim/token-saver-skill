# Security Policy

## Supported versions

The latest released version on `main` is supported. Earlier versions do not receive fixes.

## Reporting a vulnerability

Please **do not** open a public issue for a security problem.

Report it privately through GitHub:
1. Open the repository's **Security** tab and choose **Report a vulnerability** (GitHub private vulnerability reporting).
2. Describe what you found, how to reproduce it, and what the impact could be.

We will try to acknowledge reports within a few days and will credit you in the fix unless you prefer otherwise.

## What is in scope

- `scripts/token_bench.py` — path handling, parsing, or crashed/hung runs on crafted input files.
- `SKILL.md` — instructions that could cause an agent to leak data, drop a security warning, run a destructive command without warning, or ignore a negation. (Guardrail text is the security surface of this project.)
- `.github/` — CI workflow or template files.

## What is not in scope

- The heuristic token estimate being off by some percentage. It is documented as an estimate, not a tokenizer; open a normal issue with your numbers instead.
- Issues inherited from the third-party AI tools that load `SKILL.md` (Claude Code, Codex, Cursor, OpenClaw) — report those to their maintainers.
