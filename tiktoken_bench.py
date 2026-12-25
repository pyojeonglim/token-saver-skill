#!/usr/bin/env python3

"""Measure exact token counts for before/after example pairs with tiktoken.



This is intentionally separate from token_bench.py: the latter is zero-dependency

and heuristic, while this script reports counts for a named OpenAI tokenizer.

"""

from __future__ import annotations



import argparse

import json

import sys

from pathlib import Path





def pairs(root: Path):
  
    for before in sorted(root.rglob("*.before.*")):
      
        after = before.with_name(before.name.replace(".before.", ".after."))
      
        if after.exists():
          
            yield before, after
          




def main() -> int:
  
    parser = argparse.ArgumentParser(description=__doc__)
  
    parser.add_argument("path", nargs="?", type=Path, default=Path("examples"))
  
    parser.add_argument("--encoding", action="append", dest="encodings", default=None,
                        
                        help="tiktoken encoding (repeatable; default: cl100k_base,o200k_base)")
  
    parser.add_argument("--json", action="store_true")
  
    args = parser.parse_args()
  


    try:
      
        import tiktoken
      
    except ImportError:
      
        print("tiktoken_bench: install tiktoken first (pip install tiktoken)", file=sys.stderr)
      
        return 2
      


    encodings = args.encodings or ["cl100k_base", "o200k_base"]
  
    rows = []
  
    for before, after in pairs(args.path):
      
        before_text = before.read_text(encoding="utf-8")
      
        after_text = after.read_text(encoding="utf-8")
      
        row = {"case": before.name.split(".before.")[0], "before": {}, "after": {}, "reduction_pct": {}}
      
        for name in encodings:
          
            enc = tiktoken.get_encoding(name)
          
            b = len(enc.encode(before_text))
          
            a = len(enc.encode(after_text))
          
            row["before"][name] = b
          
            row["after"][name] = a
          
            row["reduction_pct"][name] = round((b - a) / b * 100, 1) if b else 0.0
          
        rows.append(row)
      


    summary = {}
  
    for name in encodings:
      
        total_before = sum(r["before"][name] for r in rows)
      
        total_after = sum(r["after"][name] for r in rows)
      
        reductions = [r["reduction_pct"][name] for r in rows]
      
        summary[name] = {
          
            "pairs": len(rows),
          
            "before": total_before,
          
            "after": total_after,
          
            "reduction_pct_of_totals": round((total_before - total_after) / total_before * 100, 1),
          
            "average_pair_reduction_pct": round(sum(reductions) / len(reductions), 1) if reductions else 0.0,
          
            "minimum_pair_reduction_pct": min(reductions) if reductions else 0.0,
          
        }
      


    payload = {"encodings": encodings, "pairs": rows, "summary": summary}
  
    if args.json:
      
        print(json.dumps(payload, ensure_ascii=False, indent=2))
      
    else:
      
        print("| Case | " + " | ".join(f"{e} 















































