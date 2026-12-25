"""Compare two models on the same letters and say whether the difference could be luck.

Usage:  python tools/compare_runs.py gold.jsonl first_predictions.jsonl second_predictions.jsonl

For each field: accuracy of both with 95% ranges, the letters only one of them got right, and an exact McNemar test on
those letters. Eleven fields are tested, so one p-value just under 0.05 is weak evidence; the last column applies
Holm's correction. "Exact" lines count a clause or quote only when it is the whole gold text and nothing more, because
the normal score accepts a longer or shorter span that contains it.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from claimback.citations import normalise  # noqa: E402
from tools.eval_extraction import FIELDS, load_gold, same  # noqa: E402


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def mcnemar(b, c):
    """Exact two-sided p-value for b letters won by one model and c by the other."""
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def holm(ps):
    out, worst = [0.0] * len(ps), 0.0
    for rank, i in enumerate(sorted(range(len(ps)), key=lambda i: ps[i])):
        worst = max(worst, min(1.0, ps[i] * (len(ps) - rank)))
        out[i] = worst
    return out


def exact(field, pred, gold):
    return normalise(str(pred or "")) == normalise(str(gold or ""))


def compare(rows, first, second):
    if not len(rows) == len(first) == len(second):
        raise ValueError(f"row counts differ: {len(rows)} letters, {len(first)} and {len(second)} answers")
    table, n = [], len(rows)
    checks = [(f, same) for f in FIELDS] + [("clause_cited", exact), ("rejection_reason_quote", exact)]
    for field, test in checks:
        a = [test(field, p.get(field), g.get(field)) for (_, g), p in zip(rows, first)]
        b = [test(field, p.get(field), g.get(field)) for (_, g), p in zip(rows, second)]
        only_a, only_b = sum(x and not y for x, y in zip(a, b)), sum(y and not x for x, y in zip(a, b))
        table.append({"field": field + (" (exact)" if test is exact else ""), "first": sum(a) / n, "second": sum(b) / n,
                      "first_range": wilson(sum(a), n), "second_range": wilson(sum(b), n),
                      "only_first": only_a, "only_second": only_b, "p": mcnemar(only_a, only_b)})
    for row, p in zip(table, holm([r["p"] for r in table[:len(FIELDS)]])):
        row["p_holm"] = p
    return table


def main(gold, first, second):
    read = lambda path: [json.loads(line) for line in open(path, encoding="utf-8") if line.strip()]  # noqa: E731
    rows = load_gold(gold)
    table = compare(rows, read(first), read(second))
    print(f"{len(rows)} letters\n{'field':32s}{'first':>20s}{'second':>20s}  only1 only2      p   holm")
    for r in table:
        cell = lambda k: f"{r[k]:.0%} ({r[k + '_range'][0]:.0%}-{r[k + '_range'][1]:.0%})"  # noqa: E731
        print(f"{r['field']:32s}{cell('first'):>20s}{cell('second'):>20s}{r['only_first']:7d}{r['only_second']:6d}{r['p']:7.3f}"
              + (f"{r['p_holm']:7.3f}" if "p_holm" in r else ""))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
