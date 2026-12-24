[English](README.md) · **한국어**

<h1 align="center">🪙 token-saver</h1>

<p align="center">
  <strong>1,806자를 넣으면 242자로 돌아옵니다. 사실은 그대로, 코드도 그대로.</strong><br />
  이제 AI는 "좋은 질문입니다!" 대신 답부터 말합니다.<br />
  <sub>Claude Code · Codex · Cursor · OpenClaw용 드롭인 <code>SKILL.md</code> 하나로 한국어·영어 답변의 군더더기를 걷어냅니다 — 손으로 쓴 예시 6쌍 실측 <strong>예상 토큰 68.5% 절감</strong>(휴리스틱 추정치, 실제 토크나이저 아님). 내 예시 쌍으로 직접 돌려보는 무의존성 벤치마크 CLI 포함.</sub>
</p>

<p align="center">
  <a href="https://github.com/pyojeonglim/token-saver-skill/stargazers"><img src="https://img.shields.io/github/stars/pyojeonglim/token-saver-skill?style=flat&label=Stars&logo=github&logoColor=white&color=171512" alt="GitHub Stars" /></a>
  <a href="https://github.com/pyojeonglim/token-saver-skill/actions/workflows/bench.yml"><img src="https://github.com/pyojeonglim/token-saver-skill/actions/workflows/bench.yml/badge.svg" alt="벤치마크 CI 상태" /></a>
  <a href="https://github.com/pyojeonglim/token-saver-skill/releases"><img src="https://img.shields.io/github/v/release/pyojeonglim/token-saver-skill?style=flat&label=release&color=0E6B63" alt="최신 릴리즈" /></a>
  <img src="https://img.shields.io/badge/%EC%98%88%EC%83%81_%ED%86%A0%ED%81%B0-%ED%8F%89%EA%B7%A0_-68.5%25-0E6B63?style=flat" alt="예상 토큰 평균 -68.5%" />
  <img src="https://img.shields.io/badge/%EB%AA%A8%EB%93%9C-lite_%C2%B7_strict_%C2%B7_ultra-C4502A?style=flat" alt="모드: lite · strict · ultra" />
  <img src="https://img.shields.io/badge/%EC%96%B8%EC%96%B4-%ED%95%9C%EA%B5%AD%EC%96%B4_%2B_English-3182F6?style=flat" alt="언어: 한국어 + English" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-171512?style=flat" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/compatible-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20OpenClaw-171512?style=flat" alt="Compatible: Claude Code · Codex · Cursor · OpenClaw" />
</p>

<p align="center">
  <a href="#skillmd란">SKILL.md란?</a> · <a href="#%EC%A7%80%EC%9B%90-%EB%8F%84%EA%B5%AC">지원 도구</a> · <a href="#%EC%84%A4%EC%B9%98">설치</a> · <a href="#before--after">Before / After</a> · <a href="#3%EB%8B%A8%EA%B3%84-%EC%95%95%EC%B6%95-%EB%AA%A8%EB%93%9C">3단계 모드</a> · <a href="#%EC%82%AD%EC%A0%9C-%EA%B8%88%EC%A7%80-%EB%AA%A9%EB%A1%9D-fluff-ban-list">금지 목록</a> · <a href="#%EC%A0%88%EB%8C%80-%EC%83%9D%EB%9E%B5-%EA%B8%88%EC%A7%80-%EC%95%88%EC%A0%84-%EC%9E%A5%EC%B9%98">안전 장치</a> · <a href="#%EB%B2%A4%EC%B9%98%EB%A7%88%ED%81%AC-token_benchpy">벤치마크</a> · <a href="#%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8%EB%B3%84-%EC%84%A4%EC%B9%98%EB%B2%95">에이전트별 설치</a>
</p>

---

## 3초 요약

URL이나 파일을 읽을 수 있는 **아무 AI 에이전트**에나 이 한 줄을 붙여 넣으세요:

```text
https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md 를 읽고
strict 모드로 따라줘. 결론부터, 인사·사과·질문 반복·중복 요약·요청 안 한 튜토리얼 금지.
숫자·경로·명령어·코드는 한 글자도 바꾸지 마. "token saver off" 할 때까지 유지.
```

또는 스킬로 설치 (한 줄):

```sh
npx skills add pyojeonglim/token-saver-skill
```

그 다음 평소처럼 말하거나 **`/token-saver`**, **"핵심만"**, **"서론 빼고"**라고 하면 됩니다.
레벨 전환은 언제든: `/token-saver lite` · `/token-saver strict` · `/token-saver ultra` · `/token-saver off`.

---

## SKILL.md란?

`SKILL.md`는 YAML frontmatter가 붙은 Markdown 파일 하나로, Claude Code·Codex·Cursor·OpenClaw 같은 에이전틱 코딩 도구가 세션 동안 지켜야 할 상시 지침으로 읽어 들이는 스킬 정의서입니다. 런타임도, API 키도 필요 없습니다. 이 저장소는 답변 문체에만 집중하는 `SKILL.md` 하나입니다 — AI 답변의 군더더기 층을 금지하고, 숫자·경로·명령어·코드는 한 글자도 바꾸지 않게 합니다.

비용은 먼저 밝혀 둡니다: 이 `SKILL.md`는 8,875자 ≈ **예상 입력 토큰 2,342개**(벤치마크와 같은 휴리스틱, frontmatter 포함)로 세션당 한 번 읽힙니다. 세션이 짧거나 코드가 답의 대부분이면 순절감은 더 작습니다 — [벤치마크](#벤치마크-token_benchpy) 아래 '솔직한 참고'를 참고하세요.

## 지원 도구

| 도구 | 읽는 위치 | 설치 |
|---|---|---|
| **Claude Code** | `.claude/skills/token-saver/SKILL.md`(프로젝트) 또는 `~/.claude/skills/token-saver/SKILL.md`(전역) | `npx skills add pyojeonglim/token-saver-skill -g` 또는 파일 복사 |
| **Codex CLI** | `~/.codex/skills/token-saver/SKILL.md` 또는 `.codex/skills/token-saver/SKILL.md` | `npx skills add pyojeonglim/token-saver-skill -g` 또는 파일 복사 |
| **Cursor** | 프로젝트 규칙 `.cursor/rules/token-saver.mdc`, 또는 agent skills 경로 | 파일 복사 또는 `npx skills add pyojeonglim/token-saver-skill` |
| **OpenClaw** | `~/.openclaw/skills/token-saver/SKILL.md` 또는 워크스페이스 `skills/` | `npx skills add pyojeonglim/token-saver-skill -g` 또는 파일 복사 |
| **그 외 채팅 에이전트** (ChatGPT, Claude.ai, Gemini, 로컬 모델…) | 원문 `SKILL.md` URL 또는 파일을 그대로 붙여넣기 | 설치 불필요 |

도구별 명령은 [에이전트별 설치법](#%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8%EB%B3%84-%EC%84%A4%EC%B9%98%EB%B2%95)에 있습니다.

---

## Before / After

[`examples/01_en_debug_502.strict.before.md`](examples/01_en_debug_502.strict.before.md) → [`examples/01_en_debug_502.strict.after.md`](examples/01_en_debug_502.strict.after.md) 실제 예시:

<table>
<tr>
<th width="50%">일반 AI 답변 · 1,806자 · 약 401 토큰</th>
<th width="50%">token-saver <code>strict</code> · 242자 · 약 64 토큰 (−84.1%)</th>
</tr>
<tr>
<td valign="top">

> Great question! The reason you're seeing 502 Bad Gateway errors is likely that your nginx reverse proxy is forwarding requests to the wrong upstream port. Let me walk you through what's happening and how to fix it.
>
> When nginx receives a request, it forwards it to the upstream server defined in your configuration. If nothing is listening on that port, nginx returns a 502 Bad Gateway error to the client. …
>
> Here's how to check and fix it step by step: 1. Open your nginx configuration file… 2. Look for the `upstream` block… 3. Compare the port… 4. Update… 5. Reload…
>
> Here is the full configuration file with the fix applied: *(20줄 설정 파일 전체 복붙)*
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

**진단·포트 번호·명령어는 똑같고, 예상 토큰만 84.1% 줄었습니다.** 20줄 설정 전체 복붙은 diff로, 5단계 튜토리얼은 확인 명령 한 줄로 바뀌었습니다.

한국어도 원어민처럼 동작합니다 — 조사와 어미는 남기고, 의례적인 말만 걷어냅니다:

<table>
<tr>
<th width="50%">일반 AI 답변 · 732자 · 약 351 토큰</th>
<th width="50%"><code>strict</code> · 287자 · 약 118 토큰 (−66.3%)</th>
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

다른 예시도 [`examples/`](examples/)에 6쌍(한·영, strict/lite/ultra) 모두 들어 있습니다:
코드 리뷰, 아키텍처 개념 설명, 한국어 회의 요약·메일 초안, 에이전트 ultra 출력.

---

## 3단계 압축 모드

| 모드 | 호출 | 쓰는 곳 | 남는 것 | 빠지는 것 | 목표 |
|---|---|---|---|---|---:|
| **`lite`** | `/token-saver lite`, "짧게" | PR·문서에서 읽을 개념 설명 | 예의, 문단, 온전한 문장 | 인사, 서두, "이제 설명하겠습니다" 메타 발언, 마무리 제안 | −35% |
| **`strict`** *(기본)* | `/token-saver`, "핵심만", "서론 빼고" | 일상 코딩 Q&A, 디버깅, 업무 요약 | 결론, 핵심 불릿, 코드 diff, 주의사항 | 금지 목록 전체 + 이어 주는 군더더기 | −55% |
| **`ultra`** | `/token-saver ultra`, "극한 압축" | 터미널 에이전트, 에이전트 간 통신 | `key=value` 사실, 명령어, 경로, 수치, diff | 산문, 모호하지 않으면 조사까지 | −70% |

`strict` 기본 답변 형태 (EN / KO):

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

`ultra`는 사람이 아니라 기계에게 주는 형식입니다:

```text
status=fail
error=Type error: Property 'id' does not exist on type 'Params'
cause=Next.js 15 params is Promise; sync destructure
file=app/products/[id]/page.tsx
fix=type Params = Promise<{ id: string }>; const { id } = await params
cmd=npm run build
```

---

## 삭제 금지 목록 (Fluff Ban List)

한국어·영어 **30개 이상** 문구를 즉시 삭제합니다 (전체 목록은 [`SKILL.md`](SKILL.md)):

**한국어** — "좋은 질문입니다!", "물론이죠!", "아래에서 자세히 설명해 드리겠습니다", "도움이 되셨길 바랍니다", "추가로 궁금한 점이 있으시면 언제든지", "결론적으로 / 요약하자면"(이미 한 말 반복), "이는 ~에 중요한 역할을 합니다", 요청 안 한 "다음 단계를 따라 해 보세요" 튜토리얼, 질문 되풀이("네, ~ 문제를 해결하려면…"), 뻔한 이점 나열, 마무리 제안.

**영어** — "Great question!", "Certainly!", "Sure, I'd be happy to help", "Here's a comprehensive breakdown", "Let me walk you through", "It's worth noting that", "In conclusion / To summarize"(반복 시), 사과 반복, 면책 문구 반복, "Hope this helps! Feel free to ask…", 요청 안 한 5단계 튜토리얼, 3줄 고쳤는데 파일 전체 복붙.

---

## 절대 생략 금지 (안전 장치)

아래 10가지는 어떤 모드에서도 압축하지 않습니다. 필요하면 온전한 문장으로 씁니다.

| # | 장치 | 이유 |
|---|---|---|
| 1 | **에러 원인** — 정확한 에러 줄 + 쉬운 원인 설명 | 사용자가 답을 찾아온 바로 그 내용 |
| 2 | **파괴적 명령 경고** — `rm -rf`, `DROP TABLE`, `git push --force`, `reset --hard`는 명령 *앞에* 경고 | 짧아서 놓친 경고는 더 비쌉니다 |
| 3 | **정확한 값** — 수치, 단위, 날짜, 가격, 버전, 경로, URL, API·환경변수명, 명령어, 종료 코드, 에러 메시지 | 한 글자만 바뀌어도 깨집니다 |
| 4 | **코드 완전성** — 실행·컴파일 가능해야 함. 변경 줄 + 문맥 2~3줄의 diff. 새 파일·요청 시·50% 이상 변경 때만 전체 파일. 기존 주석 삭제·축약 금지 | 전체 복붙 대신 diff |
| 5 | **부정어** — not, never, no, only, except, 없음, 금지, 제외 | "아니오"를 빼면 절약한 토큰보다 손해가 큽니다 |
| 6 | **단계 순서** — 압축하면 순서가 모호해지는 단계는 온전한 문장 | 순서 자체가 핵심 |
| 7 | **보안 경고 · 되돌릴 수 없는 작업 확인** — 온전한 문장으로, 끝나면 다시 압축 | 안전이 간결함보다 우선 |
| 8 | **사용자가 헷갈리거나 질문을 반복할 때** — 이해될 때까지 평문 전체 문장 | 명확함이 이깁니다 |
| 9 | **채팅 밖에 저장되는 것** — 파일, 커밋, PR·이슈 본문, 이메일, 사용자에게 보이는 문구 | 일반 문체로 씁니다. 압축 금지 |
| 10 | **사용자의 원래 질문** — 되받아 쓰거나 압축해 돌려주지 않음 | 사용자의 말은 사용자 것 |

압축과 명확함이 충돌하면 **명확함이 이깁니다.**

---

## 벤치마크: `token_bench.py`

의존성 0개(Python 3 표준 라이브러리). 장황한 답변(`*.before.*`)과 압축 답변(`*.after.*`)을 비교해 문자 수·단어 수·**한/영 가중치 근사 토큰 수**(한글 0.70 토큰/자, 라틴 0.25, 숫자 0.33, 기호 0.50, 공백 0 — cl100k/o200k 계열 BPE 기준; 양쪽에 같은 가중치를 써서 비율은 안정적) 및 절감률(%)을 계산합니다.

```sh
python3 scripts/token_bench.py examples               # 터미널 표
python3 scripts/token_bench.py examples --json        # JSON
python3 scripts/token_bench.py examples --markdown    # GitHub 표
python3 scripts/token_bench.py examples --check 50    # CI 게이트: 평균 50% 미만이면 종료 코드 1
python3 scripts/token_bench.py --pair verbose.md concise.md
```

### 이 저장소 `examples/` 실측 (6쌍, 한·영)

| Case | 모드 | 문자 전 → 후 | 단어 전 → 후 | 예상 토큰 전 → 후 | 토큰 절감 |
|---|---|---:|---:|---:|---:|
| `01_en_debug_502` | strict | 1,806 → 242 | 265 → 29 | 401 → 64 | **-84.1%** |
| `02_en_architecture` | lite | 1,974 → 725 | 289 → 102 | 439 → 163 | **-63.0%** |
| `03_ko_concept_circuit_breaker` | strict | 732 → 287 | 158 → 58 | 351 → 118 | **-66.3%** |
| `04_ko_work_summary_email` | strict | 923 → 282 | 209 → 56 | 450 → 116 | **-74.3%** |
| `05_agent_build_fix` | ultra | 1,120 → 250 | 175 → 31 | 254 → 61 | **-76.1%** |
| `06_ko_code_review` | strict | 874 → 596 | 136 → 53 | 349 → 183 | **-47.6%** |
| **합계 (6쌍)** | 혼합 | 7,429 → 2,382 (-67.9%) | 1,232 → 329 (-73.3%) | 2,244 → 704 (-68.6%) | **평균 -68.5%** (최소 -47.6%) |

```text
$ python3 scripts/token_bench.py examples --check 50
...
TOTAL (6 pairs)                 mixed  7429 → 2382   1232 → 329    2244 → 704        1,540  68.5% avg

Totals:  chars -67.9%  ·  words -73.3%  ·  tokens -68.6%

token_bench: PASS — average token reduction 68.5% >= 50.0% (6 pairs).
```

> **솔직한 참고:** 위 수치는 손으로 쓴 예시 쌍 6개를 측정한 *출력 크기*이고, 모델 A/B 실험이 아닙니다. 토큰 수는 어림치이지 실제 토크나이저가 아닙니다. 질문 종류에 따라 달라집니다 — 코드 자체가 답인 질문은 절감률이 낮습니다(`06_ko_code_review` -47.6%). 스킬이 보장하는 건 *군더더기* 층의 제거이지 고정 비율이 아닙니다. 입력 쪽도 밝히면 `SKILL.md`는 8,875자 ≈ 같은 휴리스틱 기준 **예상 입력 토큰 2,342개**(frontmatter 포함)로 세션당 한 번 읽힙니다 — 직접 재보려면:
>
> ```sh
> python3 -c "import sys; sys.path.insert(0, 'scripts'); from token_bench import estimate_tokens; print(round(estimate_tokens(open('SKILL.md', encoding='utf-8').read())))"
> ```
>
> 입출력 단가가 같고 프롬프트 캐시가 차가운 과금제에서는 순절감이 줄어듭니다.

---

## 왜 또 다른 토큰 절약 스킬인가?

이 분야의 양대 산맥 [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman)(★12만+)과 [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail)(★21만+)을 직접 읽고 벤치마킹했습니다. 좋은 점은 가져오고(답 먼저, 페이로드 원문 유지, 규칙을 깨야 하는 예외, 측정 섹션), 둘이 못 다루는 부분을 채웠습니다:

| | caveman / ponytail | **token-saver** |
|---|---|---|
| 언어 | 영어 중심, 한국어는 흉내 | **한국어 + 영어 원어민** — 조사와 자연스러운 어미는 유지, 서론·인사·사과·중복 요약만 제거 |
| 말투 | "원시인 말투" / 게으른 시니어 개발자 페르소나 | **페르소나 없음.** 팀원이나 고객에게 그대로 붙여도 되는 전문적인 출력 |
| 레벨 | caveman / ultracave / megacave | **lite / strict / ultra** — 목표 절감률과 모드별 템플릿 명시 |
| 군더더기 판별 | 암묵적 | **한·영 30개 이상 금지 문구 목록** 명시 |
| 안전 | "규칙을 깨야 할 때" | **10개 번호 안전 장치**가 모든 모드를 덮음 — 파괴적 명령 경고, 저장 산출물 예외 포함 |
| 증명 | 프록시 + 벤치마크 | **`token_bench.py`** — 표준 라이브러리만, 한/영 가중 토큰 추정, 표/JSON/마크다운, `--check` CI 게이트, 예시 6쌍 |
| 설치 | CLI / 프록시 / 플러그인 | **`SKILL.md` 한 파일** — 스킬 파일을 읽는 에이전트면 어디든 |

---

## 설치

```sh
npx skills add pyojeonglim/token-saver-skill
```

### 에이전트별 설치법

<details>
<summary><strong>Claude Code</strong></summary>

<br />

**한 줄 설치(전체 에이전트, 전역):**

```sh
npx skills add pyojeonglim/token-saver-skill -g
```

**수동(프로젝트 로컬):**

```sh
mkdir -p .claude/skills/token-saver
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o .claude/skills/token-saver/SKILL.md
```

**수동(전역):** 같은 파일을 `~/.claude/skills/token-saver/SKILL.md`에 저장.

Claude Code에서 `/token-saver`(strict), `/token-saver lite`, `/token-saver ultra`, `/token-saver status`, `/token-saver off` — 또는 "핵심만", "서론 빼고"라고 말해도 됩니다.

</details>

<details>
<summary><strong>Codex CLI</strong></summary>

<br />

```sh
mkdir -p ~/.codex/skills/token-saver
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o ~/.codex/skills/token-saver/SKILL.md
```

또는 `npx skills add pyojeonglim/token-saver-skill -g`.

Codex에서는 `$token-saver`(버전에 따라 `$` 호출) 또는 **"token-saver 스킬을 strict 모드로 써줘. 결론부터, 숫자·경로·명령어는 정확히, 인사·마무리 제안 없이."** 각주: Codex는 `~/.codex/skills/<name>/SKILL.md`와 저장소 안 `.codex/skills/`를 읽습니다.

</details>

<details>
<summary><strong>Cursor</strong></summary>

<br />

**프로젝트 규칙(항상 사용 가능):**

```sh
mkdir -p .cursor/rules
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o .cursor/rules/token-saver.mdc
```

`.cursor/rules/token-saver.mdc`의 YAML frontmatter 아래에 이 줄을 추가하면 Cursor가 항상 적용합니다:

```md
Always apply token-saver: answer first, ban greetings/apologies/restating/repeated summaries/unrequested tutorials, keep numbers, paths, commands and code exact.
```

**또는** `npx skills add pyojeonglim/token-saver-skill` 후 채팅에서 **"token-saver strict 모드로 써줘"**.

</details>

<details>
<summary><strong>OpenClaw</strong></summary>

<br />

```sh
mkdir -p ~/.openclaw/skills/token-saver
curl -fsSL https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md \
  -o ~/.openclaw/skills/token-saver/SKILL.md
```

또는 `npx skills add pyojeonglim/token-saver-skill -g`.

OpenClaw는 `~/.openclaw/skills/<name>/SKILL.md`와 워크스페이스 `skills/`를 인식합니다. "token saver strict" / "핵심만"으로 켜고, "token saver off"로 끕니다.

</details>

<details>
<summary><strong>그 외 에이전트 (ChatGPT, Claude.ai, Gemini, 로컬 모델, OpenHands…)</strong></summary>

<br />

도구 지원이 없어도 됩니다:

1. [`SKILL.md`](SKILL.md)를 대화에 복사하거나, 원문 URL을 주세요:
   `https://raw.githubusercontent.com/pyojeonglim/token-saver-skill/main/SKILL.md`
2. 한 줄 덧붙이기: *"이 스킬을 이 대화 끝까지 strict 모드로 따라줘."*
3. 선택: 자기 Before/After 쌍으로 직접 측정하려면 `scripts/token_bench.py`를 실행하면 됩니다.

</details>

---

## 저장소 구조

```text
token-saver-skill/
├── SKILL.md                 # 스킬 본체 (범용 agent-skills 표준)
├── scripts/
│   └── token_bench.py       # 표준 라이브러리만 쓰는 절감률 벤치마크 CLI
├── examples/                # Before → After 6쌍 (한·영, strict/lite/ultra)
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

### 내 예시 쌍 추가하기

```sh
cp 장황한답변.md examples/07_my_case.strict.before.md
cp 압축답변.md examples/07_my_case.strict.after.md
python3 scripts/token_bench.py examples
```

좋은 쌍의 기준: `after` 파일에 `before`에서 실제로 필요했던 **모든 숫자·경로·명령어·에러 메시지·부정어**가 남아 있고, 코드가 여전히 실행되어야 합니다. CI가 push마다 `token_bench.py examples --check 50`을 돌리므로 저장소 평균은 50% 이상을 유지해야 합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 라이선스 및 출처

MIT © 2026 Pyojeong Lim. [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman)과 [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail)의 아이디어만 벤치마킹했습니다(문구 복제 아님). 좋은 저장소이니 가서 별도 눌러 주세요. 한국어 + 영어 개발자를 위해 만들었습니다.
