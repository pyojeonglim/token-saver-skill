#!/usr/bin/env python3
"""token_bench.py — measure how much shorter token-saver answers are.

Compares verbose "before" answers with concise "after" answers and reports
characters, words, estimated tokens (Hangul / Latin weighted approximation)
and the reduction percentage. Python 3 standard library only.

Typical use
-----------
    python3 scripts/token_bench.py examples
    python3 scripts/token_bench.py examples --json
    python3 scripts/token_bench.py examples --markdown
    python3 scripts/token_bench.py examples --check 50
    python3 scripts/token_bench.py --pair verbose.md concise.md

Pair discovery
--------------
Inside any given directory the script finds:
  * ``<case>.before.<ext>`` next to ``<case>.after.<ext>``
  * ``before.md`` next to ``after.md`` in the same folder
A mode (``lite`` / ``strict`` / ``ultra``) is read from the file name when
present, otherwise defaults to ``strict``.

Token estimate
--------------
No tokenizer is bundled, so this is a transparent heuristic calibrated for
common BPE tokenizers (cl100k / o200k family) on mixed Korean + English text:

    Hangul syllable  0.70 token / char
    CJK / Kana       1.00 token / char
    Latin letter     0.25 token / char  (≈ 4 chars per token)
    Digit            0.33 token / char
    Symbol / punct   0.50 token / char
    Whitespace       0 token

Because the same weights are applied to both sides of a pair, the reduction
percentage is stable even if a real tokenizer differs by ±15% in absolute
count.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

__version__ = "1.1.0"

# ── token model weights ────────────────────────────────────────────────────
W_HANGUL = 0.70
W_CJK = 1.00
W_LATIN = 0.25
W_DIGIT = 0.33
W_SYMBOL = 0.50

MODE_NAMES = ("lite", "strict", "ultra")
DEFAULT_PATHS = ["examples"]


def _is_hangul(cp: int) -> bool:
    return (
        0xAC00 <= cp <= 0xD7A3  # syllables
        or 0x1100 <= cp <= 0x11FF  # jamo
        or 0x3130 <= cp <= 0x318F  # compatibility jamo
    )


def _is_cjk_or_kana(cp: int) -> bool:
    return (
        0x4E00 <= cp <= 0x9FFF
        or 0x3400 <= cp <= 0x4DBF
        or 0x3040 <= cp <= 0x30FF
        or 0xF900 <= cp <= 0xFAFF
    )


def estimate_tokens(text: str) -> float:
    """Return an approximate token count for mixed Korean / English text."""
    hangul = cjk = latin = digit = symbol = 0
    for ch in text:
        cp = ord(ch)
        if ch.isspace():
            continue
        if _is_hangul(cp):
            hangul += 1
        elif _is_cjk_or_kana(cp):
            cjk += 1
        elif cp < 0x80 and ch.isalpha():
            latin += 1
        elif cp < 0x80 and ch.isdigit():
            digit += 1
        elif ch.isalnum():
            # non-ASCII letters outside Hangul/CJK: count like CJK syllables
            cjk += 1
        else:
            symbol += 1
    return (
        hangul * W_HANGUL
        + cjk * W_CJK
        + latin * W_LATIN
        + digit * W_DIGIT
        + symbol * W_SYMBOL
    )


def count_words(text: str) -> int:
    """Whitespace-separated tokens that contain at least one letter/digit."""
    return sum(1 for w in text.split() if any(ch.isalnum() for ch in w))


def count_chars(text: str) -> int:
    return len(text)


def _pct(before: float, after: float) -> float:
    if before <= 0:
        return 0.0
    return (before - after) / before * 100.0


def detect_mode(filename: str) -> str:
    parts = re.split(r"[._\-]+", Path(filename).name.lower())
    for m in MODE_NAMES:
        if m in parts:
            return m
    return "strict"


@dataclass
class Metric:
    before: float
    after: float

    @property
    def saved(self) -> float:
        return self.before - self.after

    @property
    def reduction_pct(self) -> float:
        return _pct(self.before, self.after)

    def as_dict(self, integer: bool = True) -> dict:
        b = int(round(self.before)) if integer else round(self.before, 1)
        a = int(round(self.after)) if integer else round(self.after, 1)
        s = int(round(self.saved)) if integer else round(self.saved, 1)
        return {
            "before": b,
            "after": a,
            "saved": s,
            "reduction_pct": round(self.reduction_pct, 1),
        }


@dataclass
class PairResult:
    case: str
    mode: str
    before_path: Path
    after_path: Path
    chars: Metric = field(init=False)
    words: Metric = field(init=False)
    tokens: Metric = field(init=False)

    def __post_init__(self) -> None:
        before = self.before_path.read_text(encoding="utf-8")
        after = self.after_path.read_text(encoding="utf-8")
        self.chars = Metric(count_chars(before), count_chars(after))
        self.words = Metric(count_words(before), count_words(after))
        self.tokens = Metric(estimate_tokens(before), estimate_tokens(after))

    def as_dict(self) -> dict:
        return {
            "case": self.case,
            "mode": self.mode,
            "before_file": str(self.before_path),
            "after_file": str(self.after_path),
            "chars": self.chars.as_dict(),
            "words": self.words.as_dict(),
            "tokens": self.tokens.as_dict(integer=False),
        }


def _make_case(before: Path, root: Path | None) -> str:
    name = before.name
    if ".before." in name:
        label = Path(name.replace(".before.", ".")).stem  # 01_x.strict.md -> 01_x.strict
    elif name.startswith("before."):
        label = ""
    else:
        label = Path(name).stem
    # drop the mode suffix from the label: foo.strict -> foo
    label = re.sub(r"\.(lite|strict|ultra)$", "", label)
    if root is not None:
        try:
            rel_parent = before.parent.relative_to(root)
            if rel_parent.as_posix() != ".":
                return f"{rel_parent.as_posix()}/{label}" if label else rel_parent.as_posix()
        except ValueError:
            pass
    return label or "case"


def discover_pairs(raw_paths: list[str]) -> list[tuple[str, Path, Path, str, Path | None]]:
    """Return tuples of (case, before_path, after_path, mode, root)."""
    found: list[tuple[str, Path, Path, str, Path | None]] = []
    seen: set[Path] = set()

    def add(before: Path, after: Path, root: Path | None) -> None:
        key = before.resolve()
        if key in seen:
            return
        seen.add(key)
        case = _make_case(before, root)
        mode = detect_mode(before.name)
        found.append((case, before, after, mode, root))

    for raw in raw_paths:
        p = Path(raw)
        if p.is_file():
            if ".before." in p.name:
                after = p.with_name(p.name.replace(".before.", ".after."))
                if not after.exists():
                    raise FileNotFoundError(f"missing after file for {p}: expected {after.name}")
                add(p, after, None)
            elif p.name.startswith("before."):
                after = p.with_name(p.name.replace("before.", "after.", 1))
                if not after.exists():
                    raise FileNotFoundError(f"missing after file for {p}: expected {after.name}")
                add(p, after, None)
            else:
                raise ValueError(f"{p} is not a before file (expected *.before.* or before.*)")
            continue

        if not p.exists():
            raise FileNotFoundError(f"path not found: {p}")

        # Directory: *.before.* pairs (recursive) and before.md/after.md pairs
        candidates: list[tuple[Path, Path]] = []
        for before in sorted(p.rglob("*.before.*")):
            after = before.with_name(before.name.replace(".before.", ".after."))
            if after.exists():
                candidates.append((before, after))
        for before in sorted(p.rglob("before.*")):
            if before.is_file():
                after = before.with_name(before.name.replace("before.", "after.", 1))
                if after.exists():
                    candidates.append((before, after))
        for before, after in sorted(candidates, key=lambda x: x[0].as_posix()):
            add(before, after, p)

    return found


def summarize(results: list[PairResult]) -> dict:
    if not results:
        return {
            "pairs": 0,
            "chars": Metric(0, 0).as_dict(),
            "words": Metric(0, 0).as_dict(),
            "tokens": Metric(0, 0).as_dict(integer=False),
            "avg_token_reduction_pct": 0.0,
            "min_token_reduction_pct": 0.0,
            "avg_char_reduction_pct": 0.0,
            "avg_word_reduction_pct": 0.0,
        }

    char_m = Metric(sum(r.chars.before for r in results), sum(r.chars.after for r in results))
    word_m = Metric(sum(r.words.before for r in results), sum(r.words.after for r in results))
    tok_m = Metric(sum(r.tokens.before for r in results), sum(r.tokens.after for r in results))

    token_reds = [r.tokens.reduction_pct for r in results]
    char_reds = [r.chars.reduction_pct for r in results]
    word_reds = [r.words.reduction_pct for r in results]

    return {
        "pairs": len(results),
        "chars": char_m.as_dict(),
        "words": word_m.as_dict(),
        "tokens": tok_m.as_dict(integer=False),
        "avg_token_reduction_pct": round(sum(token_reds) / len(token_reds), 1),
        "min_token_reduction_pct": round(min(token_reds), 1),
        "avg_char_reduction_pct": round(sum(char_reds) / len(char_reds), 1),
        "avg_word_reduction_pct": round(sum(word_reds) / len(word_reds), 1),
    }


def _arrow(before, after) -> str:
    return f"{before} → {after}"


def render_table(results: list[PairResult], summary: dict) -> str:
    headers = ["Case", "Mode", "Chars (B→A)", "Words (B→A)", "Tokens (B→A)", "Token saved", "Reduction"]
    rows: list[list[str]] = []
    for r in results:
        rows.append(
            [
                r.case,
                r.mode,
                _arrow(r.chars.as_dict()["before"], r.chars.as_dict()["after"]),
                _arrow(r.words.as_dict()["before"], r.words.as_dict()["after"]),
                _arrow(r.tokens.as_dict()["before"], r.tokens.as_dict()["after"]),
                f"{r.tokens.saved:,.0f}".replace(",", ","),
                f"{r.tokens.reduction_pct:.1f}%",
            ]
        )
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def fmt_row(cells: list[str]) -> str:
        out = []
        for i, cell in enumerate(cells):
            if i in (0,):
                out.append(cell.ljust(widths[i]))
            else:
                out.append(cell.rjust(widths[i]))
        return "  ".join(out).rstrip()

    line = "  ".join("-" * w for w in widths)
    parts = [fmt_row(headers), line]
    parts.extend(fmt_row(r) for r in rows)
    if summary["pairs"]:
        parts.append(line)
        avg_row = [
            f"TOTAL ({summary['pairs']} pairs)",
            "mixed",
            _arrow(summary["chars"]["before"], summary["chars"]["after"]),
            _arrow(summary["words"]["before"], summary["words"]["after"]),
            _arrow(int(round(summary["tokens"]["before"])), int(round(summary["tokens"]["after"]))),
            f"{int(round(summary['tokens']['saved'])):,}",
            f"{summary['avg_token_reduction_pct']:.1f}% avg",
        ]
        parts.append(fmt_row(avg_row))
        parts.append("")
        parts.append(
            "Totals:  "
            f"chars -{summary['chars']['reduction_pct']:.1f}%  ·  "
            f"words -{summary['words']['reduction_pct']:.1f}%  ·  "
            f"tokens -{summary['tokens']['reduction_pct']:.1f}%"
        )
        parts.append(
            "Per pair token reduction: "
            + ", ".join(f"{r.case} {r.tokens.reduction_pct:.1f}%" for r in results)
        )
    return "\n".join(parts)


def render_markdown(results: list[PairResult], summary: dict) -> str:
    lines = [
        "| Case | Mode | Chars before → after | Words before → after | Est. tokens before → after | Token reduction |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for r in results:
        c = r.chars.as_dict()
        w = r.words.as_dict()
        t = r.tokens.as_dict()
        lines.append(
            f"| `{r.case}` | {r.mode} | {c['before']:,} → {c['after']:,} | "
            f"{w['before']:,} → {w['after']:,} | {t['before']:,.0f} → {t['after']:,.0f} | "
            f"**-{r.tokens.reduction_pct:.1f}%** |"
        )
    if summary["pairs"]:
        c, w, t = summary["chars"], summary["words"], summary["tokens"]
        lines.append(
            f"| **Total ({summary['pairs']} pairs)** | mixed | {c['before']:,} → {c['after']:,} (-{c['reduction_pct']:.1f}%) | "
            f"{w['before']:,} → {w['after']:,} (-{w['reduction_pct']:.1f}%) | "
            f"{t['before']:,.0f} → {t['after']:,.0f} (-{t['reduction_pct']:.1f}%) | "
            f"**avg -{summary['avg_token_reduction_pct']:.1f}%** (min -{summary['min_token_reduction_pct']:.1f}%) |"
        )
    return "\n".join(lines)


def build_payload(results: list[PairResult], summary: dict) -> dict:
    return {
        "tool": "token_bench",
        "version": __version__,
        "token_model": {
            "note": "stdlib heuristic calibrated for cl100k/o200k on mixed Korean+English",
            "hangul_tokens_per_char": W_HANGUL,
            "cjk_kana_tokens_per_char": W_CJK,
            "latin_tokens_per_char": W_LATIN,
            "digit_tokens_per_char": W_DIGIT,
            "symbol_tokens_per_char": W_SYMBOL,
        },
        "pairs": [r.as_dict() for r in results],
        "summary": summary,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="token_bench.py",
        description="Measure character, word and estimated-token reduction between verbose (before) and concise (after) answers.",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        default=None,
        help="Directory or before-file(s) to scan (default: examples/ next to the repo root).",
    )
    parser.add_argument(
        "--pair",
        nargs=2,
        action="append",
        metavar=("BEFORE", "AFTER"),
        help="Explicit before/after file pair (repeatable).",
    )
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    parser.add_argument("--markdown", action="store_true", help="Output a GitHub-flavored Markdown table.")
    parser.add_argument(
        "--check",
        type=float,
        metavar="PCT",
        default=None,
        help="Exit 1 unless the average token reduction is at least PCT (e.g. --check 50).",
    )
    parser.add_argument("--version", action="version", version=f"token_bench {__version__}")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    # Make UTF-8 output safe on legacy consoles
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
        except Exception:
            pass

    repo_root = Path(__file__).resolve().parent.parent
    raw_paths = args.paths or [str(repo_root / "examples")]
    discovered: list[tuple[str, Path, Path, str, Path | None]] = []
    try:
        if args.pair:
            for before_s, after_s in args.pair:
                before, after = Path(before_s), Path(after_s)
                if not before.is_file():
                    raise FileNotFoundError(f"before file not found: {before}")
                if not after.is_file():
                    raise FileNotFoundError(f"after file not found: {after}")
                discovered.append((_make_case(before, None), before, after, detect_mode(before.name), None))
        if args.paths or not args.pair:
            discovered.extend(discover_pairs(raw_paths))
    except (FileNotFoundError, ValueError) as exc:
        print(f"token_bench: {exc}", file=sys.stderr)
        return 1

    # de-duplicate by resolved before path, keep order
    unique: list[tuple[str, Path, Path, str, Path | None]] = []
    seen: set[Path] = set()
    for item in discovered:
        key = item[1].resolve()
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)

    if not unique:
        print("token_bench: no before/after pairs found.", file=sys.stderr)
        return 1

    results = [PairResult(case, mode, before, after) for case, before, after, mode, _root in unique]
    results.sort(key=lambda r: r.before_path.as_posix())
    summary = summarize(results)
    payload = build_payload(results, summary)

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif args.markdown:
        print(render_markdown(results, summary))
    else:
        print(render_table(results, summary))

    if args.check is not None and summary["avg_token_reduction_pct"] < args.check:
        print(
            f"\ntoken_bench: FAIL — average token reduction {summary['avg_token_reduction_pct']:.1f}% "
            f"is below required {args.check:.1f}%.",
            file=sys.stderr,
        )
        return 1
    if args.check is not None:
        print(
            f"\ntoken_bench: PASS — average token reduction {summary['avg_token_reduction_pct']:.1f}% "
            f">= {args.check:.1f}% ({summary['pairs']} pairs).",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
