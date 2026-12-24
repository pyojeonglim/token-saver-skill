# Contributing to token-saver

Thanks for helping make AI answers shorter without losing facts. Issues and pull requests are welcome — in English or Korean.

## Ways to contribute

| Contribution | Where |
|---|---|
| A new before/after example pair | `examples/` |
| A filler phrase that should be banned (Korean or English) | `SKILL.md` → Fluff Ban List |
| A guardrail that is missing or too vague | `SKILL.md` → Safety Guardrails |
| A bug or edge case in the benchmark CLI | `scripts/token_bench.py` |
| Docs fixes (typos, unclear install steps) | `README.md`, `README.ko.md` |

## Adding an example pair

1. Put your verbose answer and a token-saver-compressed version next to each other, named `<case>.<mode>.before.md` and `<case>.<mode>.after.md` (mode: `lite`, `strict`, or `ultra`).

   ```sh
   cp your-verbose-answer.md examples/07_my_case.strict.before.md
   cp your-concise-answer.md examples/07_my_case.strict.after.md
   ```

2. Check that the pair is honest:
   - every number, unit, price, path, URL, command, exit code, error message and **negation** from the before answer that was actually needed is still in the after answer;
   - code still compiles and runs, and diffs keep 2–3 lines of context;
   - no new facts were invented.

   Remove anything private: real credentials, internal hostnames, customer names, tokens.

3. Run the benchmark and the CI gate from the repository root:

   ```sh
   python3 -m py_compile scripts/token_bench.py
   python3 scripts/token_bench.py examples
   python3 scripts/token_bench.py examples --check 50
   ```

   CI (`.github/workflows/bench.yml`) runs the same checks on every push and pull request. The average token reduction across all pairs must stay at or above **50%**.

## Changing SKILL.md

- Keep the frontmatter fields (`name`, `description`, `license`, `metadata`) valid YAML, and keep `description` under 1,024 characters.
- Keep the change small: one phrase or one rule per pull request.
- Run the benchmark commands above. The skill's own text is not part of the benchmark, but it is what users pay as input, so check its estimated tokens before and after:

  ```sh
  python3 -c "import sys; sys.path.insert(0, 'scripts'); from token_bench import estimate_tokens; print(round(estimate_tokens(open('SKILL.md', encoding='utf-8').read())))"
  ```

## Pull requests

- One topic per PR, and fill in the pull request template.
- Say what you measured: the commands you ran and their before/after numbers.
- If you changed `README.md`, update `README.ko.md` the same way (or note that you cannot, and a maintainer will).
- Commit messages follow Conventional Commits style: `docs:`, `feat:`, `fix:`, `test:`, `chore:` (English or Korean).

## Reporting bugs and security issues

- Bugs: open an issue with the bug report template, including your Python version and the exact command you ran.
- Security problems: please do **not** open a public issue. Follow [SECURITY.md](SECURITY.md).

## Code of Conduct

By participating in this project you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
