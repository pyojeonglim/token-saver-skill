## What this changes

<!-- One paragraph. Link the issue if there is one: Closes #123 -->

## Type

- [ ] `docs` — README, CONTRIBUTING, comments
- [ ] `feat` — new example pair, ban-list phrase, guardrail, or CLI feature
- [ ] `fix` — bug in SKILL.md, token_bench.py, or docs
- [ ] `chore` — CI, templates, housekeeping

## Checks

- [ ] `python3 -m py_compile scripts/token_bench.py` passes
- [ ] `python3 scripts/token_bench.py examples --check 50` passes
- [ ] New or changed example pairs keep every needed number, path, command, error message and negation, and code still runs
- [ ] For `SKILL.md` changes: frontmatter (`name`, `description`, `license`, `metadata`) is still valid YAML and every number, path and command in the rules is exact
- [ ] If `README.md` changed, `README.ko.md` was updated the same way (or noted below)
- [ ] No secrets, private hostnames, customer names, or tokens in any file or example

## Measure (if the benchmark changed)

<!-- Paste the summary line: `token_bench: PASS — average token reduction ...` -->

```text
before:
after:
```
