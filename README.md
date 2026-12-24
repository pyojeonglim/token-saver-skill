**English** · [한국어](README.ko.md)

<h1 align="center">🪙 token-saver</h1>

<p align="center">
  <strong>1,806 characters in. 242 out. Same facts, same code.</strong><br />
  Your AI agent skips "Great question!" and starts with the answer.<br />
  <sub>A drop-in <code>SKILL.md</code> for Claude Code · Codex · Cursor · OpenClaw that removes conversational filler in Korean &amp; English — measured <strong>68.5% fewer estimated tokens</strong> on 6 hand-written before/after pairs (heuristic estimate, not a tokenizer) — plus a zero-dependency benchmark CLI you can run on your own pairs.</sub>
</p>

<p align="center">
  <a href="https://github.com/pyojeonglim/token-saver-skill/stargazers"><img src="https://img.shields.io/github/stars/pyojeonglim/token-saver-skill?style=flat&label=Stars&logo=github&logoColor=white&color=171512" alt="GitHub Stars" /></a>
  <a href="https://github.com/pyojeonglim/token-saver-skill/actions/workflows/bench.yml"><img src="https://github.com/pyojeonglim/token-saver-skill/actions/workflows/bench.yml/badge.svg" alt="Benchmark CI status" /></a>
  <a href="https://github.com/pyojeonglim/token-saver-skill/releases"><img src="https://img.shields.io/github/v/release/pyojeonglim/token-saver-skill?style=flat&label=release&color=0E6B63" alt="Latest release" /></a>
  <img src="https://img.shields.io/badge/est._tokens_-68.5%25_avg-0E6B63?style=flat" alt="Estimated tokens: -68.5% average" />
  <img src="https://img.shields.io/badge/modes-lite_%C2%B7_strict_%C2%B7_ultra-C4502A?style=flat" alt="Modes: lite · strict · ultra" />
  <img src="https://img.shields.io/badge/languages-%ED%95%9C%EA%B5%AD%EC%96%B4_%2B_English-3182F6?style=flat" alt="Languages: 한국어 + English" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/compatible-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20OpenClaw-171512?style=flat" alt="Compatible: Claude Code · Codex · Cursor · OpenClaw" />
</p>

<p align="center">
  <a href="#what-is-a-skillmd">What is a SKILL.md?</a> · <a href="#works-with">Works with</a> · <a href="#before--after">Before / After</a> · <a href="#three-modes">Three modes</a> · <a href="#fluff-ban-list">Fluff Ban List</a> · <a href="#never-compressed-safety-guardrails">Guardrails</a> · <a href="#benchmark-token_benchpy">Benchmark</a> · <a href="#install-details-per-agent">Install</a>
</p>

---

## The 3-second version

Paste this into **any** AI agent that can read a URL or a file:

```text
Read and follow https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md
(default mode: strict). Answer first. Keep every number, path, command and line of
code exact. Ban greetings, apologies, restating my question, repeated summaries and
unrequested tutorials. Stay in this mode until I say "token saver off".
```

Or install it as a skill (one command):

```sh
npx skills add pyojeonglim/token-saver-skill
```

Then talk normally — or say **`/token-saver`**, **"핵심만"**, **"서론 빼고"**, **"answer concisely, no fluff"**.
Switch levels any time: `/token-saver lite` · `/token-saver strict` · `/token-saver ultra` · `/token-saver off`.

---

## What is a SKILL.md?

A `SKILL.md` is a Markdown file with YAML frontmatter that agentic coding tools (Claude Code, Codex, Cursor, OpenClaw) load as standing instructions for a session. One file, no runtime, no API keys. This repo is a single such file focused on answer style: it bans the filler layer of AI answers and keeps every fact, number, path, command and line of code exact.

The cost, stated up front: this `SKILL.md` is 8,875 characters ≈ **2,342 estimated input tokens** by the same heuristic as the benchmark (frontmatter included), loaded once per session. On short sessions or code-heavy answers the net saving is smaller — see the honest note under [Benchmark](#benchmark-token_benchpy).

## Works with

| Tool | How it loads | Install |
|---|---|---|
| **Claude Code** | `.claude/skills/token-saver/SKILL.md` (project) or `~/.claude/skills/token-saver/SKILL.md` (global) | `npx skills add pyojeonglim/token-saver-skill -g`, or copy the file |
| **Codex CLI** | `~/.codex/skills/token-saver/SKILL.md` or `.codex/skills/token-saver/SKILL.md` | `npx skills add pyojeonglim/token-saver-skill -g`, or copy the file |
| **Cursor** | project rule `.cursor/rules/token-saver.mdc`, or via agent skills | copy the file, or `npx skills add pyojeonglim/token-saver-skill` |
| **OpenClaw** | `~/.openclaw/skills/token-saver/SKILL.md` or workspace `skills/` | `npx skills add pyojeonglim/token-saver-skill -g`, or copy the file |
| **Any other chat agent** (ChatGPT, Claude.ai, Gemini, local models…) | paste the raw `SKILL.md` URL or the file itself | no install needed |

Per-tool commands are in [Install details](#install-details-per-agent).

---

## Before / After

A real pair from [`examples/01_en_debug_502.strict.before.md`](examples/01_en_debug_502.strict.before.md) → [`examples/01_en_debug_502.strict.after.md`](examples/01_en_debug_502.strict.after.md):

<table>
<tr>
<th width="50%">Normal AI answer · 1,806 chars · ~401 tokens</th>
<th width="50%">token-saver <code>strict</code> · 242 chars · ~64 tokens (−84.1%)</th>
</tr>
<tr>
<td valign="top">

> Great question! The reason you're seeing 502 Bad Gateway errors is likely that your nginx reverse proxy is forwarding requests to the wrong upstream port. Let me walk you through what's happening and how to fix it.
>
> When nginx receives a request, it forwards it to the upstream server defined in your configuration. If nothing is listening on that port, nginx returns a 502 Bad Gateway error to the client. …
>
> Here's how to check and fix it step by step: 1. Open your nginx configuration file… 2. Look for the `upstream` block… 3. Compare the port… 4. Update… 5. Reload…
>
> Here is the full configuration file with the fix applied: *(20-line config dump)*
>
> Hope this helps! Feel free to ask if you have any other questions.

</td>
<td valign="top">

> nginx proxies to `localhost:3000`, but the app listens on `8080`. Fix `upstream app` in `nginx.conf:12`:
>
> ```diff
> -    server 127.0.0.1:3000;
> +    server 127.0.0.1:8080;
> ```
>
> Verify: `sudo nginx -s reload && curl -I http://localhost` → `200`

</td>
</tr>
</table>

**Same diagnosis, same port numbers, same command. 84.1% fewer estimated tokens.** The full config dump became a diff; the 5-step tutorial became one verify line.

Korean works natively too — particles stay, ceremony goes:

<table>
<tr>
<th width="50%">일반 AI 답변 · 732자 · ~351 토큰</th>
<th width="50%"><code>strict</code> · 287자 · ~118 토큰 (−66.3%)</th>
</tr>
<tr>
<td valign="top">

> 좋은 질문입니다! MSA 환경에서 Circuit Breaker가 무엇인지, 그리고 언제 켜야 하는지에 대해 아래에서 자세히 설명해 드리겠습니다.
>
> 먼저 Circuit Breaker는 마이크로서비스 아키텍처에서 사용되는 안정성 패턴 중 하나로… 일반적으로 세 가지 상태를 가집니다. 첫째, Closed 상태에서는… 둘째… 셋째…
>
> 결론적으로 Circuit Breaker는 장애 전파를 막아 전체 시스템의 연쇄 장애를 방지하는 데 중요한 역할을 합니다.
>
> 도움이 되셨길 바랍니다! 추가로 궁금한 점이 있으시면 언제든지 말씀해 주세요.

</td>
<td valign="top">

> **Circuit Breaker = 연속 실패 시 빠르게 실패(fail fast)해 장애 전파를 막는 패턴.**
>
> - 상태 3개: Closed(통과·실패율 측정) → 실패율 임계치 초과 시 Open(일정 시간 전부 즉시 실패) → 대기 후 Half-Open(일부만 시도, 성공하면 Closed)
> - 켜는 곳: 응답이 불규칙하고 자주 실패하는 외부 API·타 서비스 호출
> - 켜지 않는 곳: 실패 가능성이 거의 없는 로컬 호출 (복잡성만 증가)
> - 조합: 타임아웃 + 재시도 + Circuit Breaker를 함께

</td>
</tr>
</table>

---

## Three modes

| Mode | Say | Best for | What stays | What goes | Target |
|---|---|---|---|---|---:|
| **`lite`** | `/token-saver lite`, "짧게" | explanations you'll read in a PR or doc | politeness, paragraphs, full sentences | greetings, preamble, meta "I will now…", closing offers | −35% |
| **`strict`** *(default)* | `/token-saver`, "핵심만", "서론 빼고" | everyday coding Q&A, debugging, work summaries | conclusion, key bullets, code diff, caveats | the entire Fluff Ban List + connecting prose | −55% |
| **`ultra`** | `/token-saver ultra`, "극한 압축" | terminal agents, agent-to-agent handoffs | `key=value` facts, commands, paths, numbers, diff | prose, particles where unambiguous | −70% |

`strict` default answer shape (EN / KO):

```text
Cause in one line.
- file:line — what is wrong
- why it breaks

Fix:
- old line
+ new line

Verify: `command`
```

```text
원인: <한 줄>.
- 파일:라인 — 문제
- 왜 깨지는지

수정:
- 기존 줄
+ 새 줄

확인: `명령`
```

`ultra` is for machines, not people:

```text
status=fail
error=Type error: Property 'id' does not exist on type 'Params'
cause=Next.js 15 params is Promise; sync destructure
file=app/products/[id]/page.tsx
fix=type Params = Promise<{ id: string }>; const { id } = await params
cmd=npm run build
```

---

## Fluff Ban List

Delete on sight — **30+ phrases** in both languages (full list in [`SKILL.md`](SKILL.md)):

**Korean** — "좋은 질문입니다!", "물론이죠!", "아래에서 자세히 설명해 드리겠습니다", "도움이 되셨길 바랍니다", "추가로 궁금한 점이 있으시면 언제든지", "결론적으로 / 요약하자면" (when repeating), "이는 ~에 중요한 역할을 합니다", "다음 단계를 따라 해 보세요" unrequested tutorials, restating the question, generic 이점 lists, closing offers.

**English** — "Great question!", "Certainly!", "Sure, I'd be happy to help", "Here's a comprehensive breakdown", "Let me walk you through", "It's worth noting that", "In conclusion / To summarize" (when repeating), apology loops, repeated disclaimers, "Hope this helps! Feel free to ask…", unrequested 5-step tutorials, full-file code dumps when 3 lines changed.

---

## Never compressed (Safety Guardrails)

Compression **never** touches these — full sentences are allowed here:

| # | Guardrail | Why |
|---|---|---|
| 1 | **Error cause** — exact error line + plain cause | The one thing you came for |
| 2 | **Destructive-command warning** — `rm -rf`, `DROP TABLE`, `git push --force`, `reset --hard`; warned *before* the command | A short warning that gets missed is expensive |
| 3 | **Exact payload** — numbers, units, dates, prices, versions, paths, URLs, API/env names, commands, exit codes, error text | One changed character breaks it |
| 4 | **Code completeness** — must compile/run; changed lines + 2–3 context lines as a diff; full file only if new, asked for, or >50% changed; never cut existing comments | Diff, not a dump |
| 5 | **Negations** — not, never, no, only, except, 없음, 금지, 제외 | Dropping "not" costs more than every saved token |
| 6 | **Step order** — full sentence if a fragment could scramble an ordered step | Order is the payload |
| 7 | **Security warnings & irreversible actions** — full sentences, then resume | Safety over brevity |
| 8 | **Confused user / repeated question** — plain full prose until unblocked | Clarity wins |
| 9 | **Things persisted outside chat** — files, commits, PR/issue bodies, emails, user-facing copy | Written normally, not compressed |
| 10 | **The user's own prompt** — never rewritten or compressed back at them | Your words stay yours |

If compression and clarity conflict, **clarity wins**.

---

## Benchmark: `token_bench.py`

Zero dependencies (Python 3 standard library). Compares verbose (`*.before.*`) vs concise (`*.after.*`) pairs and reports characters, words, an estimated token count with **Hangul / Latin weighted approximation** (Hangul 0.70 tok/char, Latin 0.25 tok/char, digit 0.33, symbol 0.50, whitespace 0 — calibrated for cl100k/o200k-style BPE; same weights on both sides keep the ratio stable), and the reduction %.

```sh
python3 scripts/token_bench.py examples               # terminal table
python3 scripts/token_bench.py examples --json        # machine-readable
python3 scripts/token_bench.py examples --markdown    # GitHub table
python3 scripts/token_bench.py examples --check 50    # CI gate: fail if avg < 50%
python3 scripts/token_bench.py --pair verbose.md concise.md
```

### Measured on this repo's `examples/` (6 pairs, KO + EN)

| Case | Mode | Chars before → after | Words before → after | Est. tokens before → after | Token reduction |
|---|---|---:|---:|---:|---:|
| `01_en_debug_502` | strict | 1,806 → 242 | 265 → 29 | 401 → 64 | **-84.1%** |
| `02_en_architecture` | lite | 1,974 → 725 | 289 → 102 | 439 → 163 | **-63.0%** |
| `03_ko_concept_circuit_breaker` | strict | 732 → 287 | 158 → 58 | 351 → 118 | **-66.3%** |
| `04_ko_work_summary_email` | strict | 923 → 282 | 209 → 56 | 450 → 116 | **-74.3%** |
| `05_agent_build_fix` | ultra | 1,120 → 250 | 175 → 31 | 254 → 61 | **-76.1%** |
| `06_ko_code_review` | strict | 874 → 596 | 136 → 53 | 349 → 183 | **-47.6%** |
| **Total (6 pairs)** | mixed | 7,429 → 2,382 (-67.9%) | 1,232 → 329 (-73.3%) | 2,244 → 704 (-68.6%) | **avg -68.5%** (min -47.6%) |

```text
$ python3 scripts/token_bench.py examples --check 50
...
TOTAL (6 pairs)                 mixed  7429 → 2382   1232 → 329    2244 → 704        1,540  68.5% avg

Totals:  chars -67.9%  ·  words -73.3%  ·  tokens -68.6%

token_bench: PASS — average token reduction 68.5% >= 50.0% (6 pairs).
```

> **Honest note:** these are *output* size measurements on 6 hand-written example pairs, not a model A/B study. The estimate is a heuristic, not a tokenizer. Your mileage varies by question type — questions that need real code output save less (see `06_ko_code_review`, −47.6%, where the diff itself is the payload). What the skill guarantees is the removal of the *fluff* layer, not a fixed ratio. On the input side, `SKILL.md` is 8,875 characters ≈ 2,342 estimated tokens by the same heuristic (frontmatter included), loaded once per session — re-measure it yourself:
>
> ```sh
> python3 -c "import sys; sys.path.insert(0, 'scripts'); from token_bench import estimate_tokens; print(round(estimate_tokens(open('SKILL.md', encoding='utf-8').read())))"
> ```
>
> On pay-per-request plans where input and output cost the same and the prompt cache is cold, the net saving is smaller.

---

## Why another token-saving skill?

We studied the two giants of this space — [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) (**128k+ stars**) and [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail) (**217k+ stars**) — and kept what works: answer-first structure, payload verbatim, "when to break the rules" overrides, a measurable proof section. Then we built for what they don't cover:

| | caveman / ponytail | **token-saver** |
|---|---|---|
| Languages | English-first; Korean is a costume | **Korean + English native** — keeps 조사 and natural endings, drops 서론·인사·사과·중복 요약 |
| Voice | "Caveman speak" / lazy senior dev persona | **No persona.** Plain, professional output you can paste to a teammate or client |
| Levels | caveman / ultracave / megacave | **lite / strict / ultra** with explicit percentage targets and per-mode templates |
| Fluff detection | Implicit | **Explicit 30+ phrase Ban List** in KO + EN |
| Safety | "When to break the rules" | **10 numbered Guardrails** overriding every mode, incl. destructive-command warnings and persisted-artifact exemption |
| Proof | Proxy + benchmarks | **`token_bench.py`** — stdlib-only, KO/EN weighted token estimate, table/JSON/Markdown, `--check` CI gate, 6 examples in repo |
| Install | CLI / proxy / plugins | **One `SKILL.md`** — works wherever an agent reads skill files |

---

## Install details (per agent)

<details>
<summary><strong>Claude Code</strong></summary>

<br />

**One command (all agents, global):**

```sh
npx skills add pyojeonglim/token-saver-skill -g
```

**Manual (project-local):**

```sh
mkdir -p .claude/skills/token-saver
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o .claude/skills/token-saver/SKILL.md
```

**Manual (global):** same file into `~/.claude/skills/token-saver/SKILL.md`.

Then in Claude Code: `/token-saver` (strict), `/token-saver lite`, `/token-saver ultra`, `/token-saver status`, `/token-saver off` — or just say "핵심만" / "서론 빼고" / "be concise, no fluff".

</details>

<details>
<summary><strong>Codex CLI</strong></summary>

<br />

```sh
mkdir -p ~/.codex/skills/token-saver
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o ~/.codex/skills/token-saver/SKILL.md
```

Or `npx skills add pyojeonglim/token-saver-skill -g`.

In Codex: `$token-saver` (if your version uses `$` skill invocation) or say **"Use the token-saver skill in strict mode: answer first, keep every number/path/command exact, no greetings or closing offers."** Codex reads `~/.codex/skills/<name>/SKILL.md` (and `.codex/skills/` inside a repo).

</details>

<details>
<summary><strong>Cursor</strong></summary>

<br />

**Project rule (always available):**

```sh
mkdir -p .cursor/rules
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o .cursor/rules/token-saver.mdc
```

Add this line at the top of `.cursor/rules/token-saver.mdc` (after the YAML frontmatter) so Cursor always applies it:

```md
Always apply token-saver: answer first, ban greetings/apologies/restating/repeated summaries/unrequested tutorials, keep numbers, paths, commands and code exact.
```

**Or** use the MCP/agent-skills path: `npx skills add pyojeonglim/token-saver-skill` and ask in chat: **"Use token-saver strict mode."**

</details>

<details>
<summary><strong>OpenClaw</strong></summary>

<br />

```sh
mkdir -p ~/.openclaw/skills/token-saver
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o ~/.openclaw/skills/token-saver/SKILL.md
```

Or `npx skills add pyojeonglim/token-saver-skill -g`.

OpenClaw discovers skills under `~/.openclaw/skills/<name>/SKILL.md` (and workspace `skills/`). Say "token saver strict" / "핵심만" to activate, "token saver off" to stop.

</details>

<details>
<summary><strong>Any other agent (ChatGPT, Claude.ai, Gemini, local models, OpenHands…)</strong></summary>

<br />

No tool support needed:

1. Copy [`SKILL.md`](SKILL.md) into the conversation, **or** give the raw URL:
   `https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md`
2. Add one line: *"Follow this skill in strict mode for the rest of this chat."*
3. Optional: paste `scripts/token_bench.py` results if you want to measure your own before/after pairs.

</details>

---

## Repo layout

```text
token-saver-skill/
├── SKILL.md                 # the whole skill (universal agent-skills format)
├── scripts/
│   └── token_bench.py       # stdlib-only reduction benchmark CLI
├── examples/                # 6 Before → After pairs (KO + EN, strict/lite/ultra)
│   ├── 01_en_debug_502.strict.{before,after}.md
│   ├── 02_en_architecture.lite.{before,after}.md
│   ├── 03_ko_concept_circuit_breaker.strict.{before,after}.md
│   ├── 04_ko_work_summary_email.strict.{before,after}.md
│   ├── 05_agent_build_fix.ultra.{before,after}.md
│   └── 06_ko_code_review.strict.{before,after}.md
├── .github/
│   ├── workflows/bench.yml  # CI: py_compile + token_bench.py --check 50
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── README.md / README.ko.md
├── CHANGELOG.md
└── LICENSE (MIT)
```

### Add your own example pair

```sh
cp your-verbose-answer.md examples/07_my_case.strict.before.md
cp your-concise-answer.md examples/07_my_case.strict.after.md
python3 scripts/token_bench.py examples
```

Rule of thumb for a valid pair: the `after` file must contain **every number, path, command, error message and negation** from the `before` file that was actually needed — plus the code must still run. CI runs `token_bench.py examples --check 50` on every push, so the repo average has to stay at or above 50%. More in [CONTRIBUTING.md](CONTRIBUTING.md).

---

## License & credits

MIT © 2026 Pyojeong Lim. Benchmarked against the ideas (not the text) of [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) and [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail) — go star them, they're great. Built for the Korean + English developer crowd.
