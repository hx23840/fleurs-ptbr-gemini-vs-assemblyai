"""Command-line evaluator for CSV files containing reference and hypothesis columns."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from . import evaluate_corpus


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="fleurs-ptbr-eval",
        description="Compute corpus-level Brazilian Portuguese ASR WER & CER from a CSV file.",
    )
    parser.add_argument("csv_path", help="Path to CSV containing reference and hypothesis text.")
    parser.add_argument("--ref-col", default="reference", help="Reference column name (default: reference).")
    parser.add_argument("--hyp-col", default="hypothesis", help="Hypothesis column name (default: hypothesis).")
    parser.add_argument("--provider-col", default="provider", help="Optional provider grouping column.")
    parser.add_argument("--matched-only", action="store_true", help="Filter rows where included_in_matched_score is True.")
    args = parser.parse_args(argv)

    groups: dict[str, list[tuple[str, str]]] = {}
    with open(args.csv_path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            if args.matched_only and str(row.get("included_in_matched_score", "")).lower() != "true":
                continue
            ref = row.get(args.ref_col)
            hyp = row.get(args.hyp_col)
            if ref is None or hyp is None:
                continue
            key = row.get(args.provider_col, "all") or "all"
            groups.setdefault(key, []).append((ref, hyp))

    if not groups:
        print("No valid (reference, hypothesis) rows found.", file=sys.stderr)
        return 1

    report = {}
    for key, pairs in sorted(groups.items()):
        metrics = evaluate_corpus(pairs)
        report[key] = {
            "pairs": metrics.pairs,
            "wer": round(metrics.wer, 6),
            "cer": round(metrics.cer, 6),
            "word_edits": metrics.word_edits,
            "reference_words": metrics.reference_words,
            "char_edits": metrics.char_edits,
            "reference_chars": metrics.reference_chars,
        }

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
