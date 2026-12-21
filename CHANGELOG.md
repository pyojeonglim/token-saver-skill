# Changelog

All notable changes to **token-saver** are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/); versioning follows [SemVer](https://semver.org/).

## [1.0.0] — 2026-12-21

### Added
- `SKILL.md` — universal agent skill (Claude Code / Codex / Cursor / OpenClaw) with:
  - three compression modes: `lite` (~35%), `strict` default (~55%), `ultra` (~70%)
  - Korean + English Fluff Ban List (30+ phrases)
  - 10 Safety Guardrails that override every mode (error cause, destructive-command warnings,
    exact payload, code completeness, negations, step order, security warnings, confusion,
    persisted artifacts, user prompt untouched)
  - Korean / English language rules (particles kept, natural endings, no broken telegram-speak)
  - `strict` / `ultra` output templates and Before → After examples
  - mode commands (`/token-saver lite|strict|ultra|status|off`) and a pre-send checklist
- `scripts/token_bench.py` — zero-dependency Python 3 CLI comparing `*.before.*` / `*.after.*`
  pairs: characters, words, Hangul/Latin weighted estimated tokens, reduction %, table / JSON /
  Markdown output, `--pair`, `--check PCT` CI gate.
- `examples/` — 6 Before → After pairs:
  - `01_en_debug_502` (strict, EN debugging)
  - `02_en_architecture` (lite, EN concept)
  - `03_ko_concept_circuit_breaker` (strict, KO concept)
  - `04_ko_work_summary_email` (strict, KO work summary + email)
  - `05_agent_build_fix` (ultra, agent-to-agent)
  - `06_ko_code_review` (strict, KO code review with diff)
- `README.md` (English) and `README.ko.md` (Korean): hook, badges, Before/After comparison,
  benchmark results, one-line copy-paste prompt, per-agent install details in `<details>`.
- `LICENSE` (MIT).

### Benchmark snapshot (v1.0.0)
- 6 pairs · 7,429 → 2,382 chars (−67.9%) · 1,232 → 329 words (−73.3%) · 2,244 → 704 est. tokens (−68.6%)
- Average per-pair token reduction: **68.5%** (min 47.6%, max 84.1%) — `--check 50` PASS
