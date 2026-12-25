"""Join the older v2 letters (exported from Adaption) with v3 into one training file.

Usage:  python tools/dataset_v3/combine.py v2_export.jsonl data/v3/train_upload.jsonl data/v3/run2_upload.jsonl

v2 was labelled more loosely than v3, and mixed labelling teaches a model to be inconsistent. So each v2 row must pass
the dataset checker, then follow the v3 rules: a claim type the letter never names becomes null, a claim or reference
number labelled as the policy number becomes null, a clause label gains the number printed in front of it, and rows that can't be repaired safely are dropped. Rows sharing
twelve words in a row with a test letter are dropped too.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from run_model import instructed  # noqa: E402
from validate_dataset import GROUNDS, IN_KEYS, REQUIRED, check, load, pick  # noqa: E402

TESTS = ["test_v1_held_out.jsonl", "test_v3_hard.jsonl"]
NAMED = {"cashless": r"cashless", "reimbursement": r"reimburs", "partial_settlement": r"part(ial|ly)?[ -]+(settle|payment|paid)"}


def runs(text, n=12):
    words = re.findall(r"[^\s.,;:!?()\"'“”‘’]+", text.lower())
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def convert(row, held_out):
    """(row ready to upload, None) or (None, why it was dropped)."""
    problems, gold = check(row)
    if problems:
        return None, problems[0].split(":")[0]
    letter = str(pick(row, IN_KEYS))
    gold, flat = {k: gold[k] or None for k in REQUIRED}, re.sub(r"\s+", " ", letter)
    if gold["claim_type"] and not re.search(NAMED[gold["claim_type"]], letter, re.I):
        gold["claim_type"] = None
    number = gold["policy_number"]
    if number:
        p = re.escape(str(number))
        if str(number) not in flat:
            return None, "policy number not printed"
        if re.search(r"(claim|ref|file|intimation)[^\n]{0,20}" + p, letter, re.I) and not re.search(r"polic(y|ies)[^\n]{0,20}" + p, letter, re.I):
            gold["policy_number"] = None
    if not gold["rejection_reason_quote"] or flat.count(re.sub(r"\s+", " ", gold["rejection_reason_quote"])) != 1:
        return None, "reason sentence not copied exactly once"
    clause = gold["clause_cited"]
    if clause:
        clause = re.sub(r"\s+", " ", clause)
        if clause not in flat:
            return None, "clause not an exact copy"
        start, end = flat.index(clause), flat.index(clause) + len(clause)
        number = re.search(r"\b(clause|section)\s*(no\.?\s*)?\d[\d.()a-z]*[\s:,\-–—(\"'“‘]*$", flat[max(0, start - 30):start], re.I)
        if number:  # v3 labels keep the number with the wording, so widen the span and keep its closing quote mark
            end += flat[end:end + 1] in tuple("\"'”’")
            clause = flat[start - len(number.group(0)):end]
        gold["clause_cited"] = clause
    if any(g in letter for g in GROUNDS):
        return None, "label printed in the letter"
    if runs(letter) & held_out:
        return None, "overlaps a test letter"
    return {"prompt": instructed(letter), "completion": json.dumps(gold, ensure_ascii=False)}, None


def main(v2_path, v3_path, out_path):
    held_out = set()
    for name in TESTS:
        for row in load(str(ROOT / "eval" / name)):
            held_out |= runs(str(pick(row, IN_KEYS)))
    kept, dropped = [], Counter()
    for row in load(v2_path):
        new, why = convert(row, held_out)
        kept.append(new) if new else dropped.update([why])
    rows = load(v3_path)
    v3_rows, seen, unique = len(rows), set(), []
    for r in kept + rows:
        if r["prompt"] not in seen:
            seen.add(r["prompt"])
            unique.append(r)
    with open(out_path, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in unique)
    print(f"v2 kept: {len(kept)}   dropped: {sum(dropped.values())}   v3: {v3_rows}   written: {len(unique)}")
    for why, n in dropped.most_common():
        print(f"  {n:5d}  {why}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
