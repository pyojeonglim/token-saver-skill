---
name: Bug report
about: Something in SKILL.md, the benchmark CLI, or the docs behaves wrong
title: "fix: "
labels: bug
assignees: ""
---

## What happened

<!-- One or two lines: what you ran or asked, and what came back. -->

## Expected

<!-- What you expected instead. -->

## Steps to reproduce

1.
2.
3.

## Environment

- Tool and version (e.g. Claude Code 2.x, Codex CLI, Cursor, OpenClaw, plain chat):
- Python version (for `token_bench.py`): `python3 --version`
- OS:
- Skill version (SKILL.md frontmatter `metadata.version`):

## Command output (for benchmark or CLI issues)

```text
paste output of: python3 scripts/token_bench.py examples --check 50
```

## Before / after sample (for SKILL.md issues)

<!-- If the agent produced a bad answer, paste the prompt and answer with secrets removed. -->

## Checklist

- [ ] I removed private data (tokens, internal hostnames, customer names) from everything above.
- [ ] I searched existing issues first.
