import json
import re
import sys
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from dataset_v3 import bank as B, make  # noqa: E402
from tools import compare_runs  # noqa: E402
from tools.eval_extraction import load_gold  # noqa: E402


@pytest.fixture(scope="module")
def data(tmp_path_factory):
    out = tmp_path_factory.mktemp("v3")
    make.main(out)
    return {p.stem: [json.loads(line) for line in open(p, encoding="utf-8")] for p in out.glob("*.jsonl")}


def words(text):
    return re.split(r"[\s.,:;'\"()|/-]+", text.lower())  # not \w: it splits Tamil and Hindi inside words


def shingles(text, n=8):
    w = words(text)
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def test_committed_test_set_is_what_the_generator_writes(data):
    saved = [json.loads(line) for line in open(ROOT / "eval/test_v3_hard.jsonl", encoding="utf-8")]
    assert saved == data["test_hard"]


def test_sizes_balance_and_labels(data):
    assert (len(data["train"]), len(data["dev"]), len(data["test_hard"])) == (1500, 100, 300)
    for name, rows in data.items():
        if name == "train_upload":
            continue
        grounds = Counter(json.loads(r["completion"])["rejection_ground"] for r in rows)
        assert len(set(grounds.values())) == 1 and len(grounds) == 10
        assert all(r["meta"]["synthetic"] is True for r in rows)
    first = Counter(json.loads(r["completion"])["rejection_ground"] for r in data["test_hard"][:100])
    assert set(first.values()) == {10}


def test_every_row_passes_the_strict_check(data):
    for name in ("train", "dev", "test_hard"):
        for r in data[name]:
            assert make.strict_check(r["prompt"], json.loads(r["completion"])) == []


def test_train_and_test_share_no_wording(data):
    for table in (B.INSURERS, B.TPAS, B.HOSPITALS, B.CITIES, B.PEOPLE, B.PAST, B.DOCS, B.GENERAL_DX, B.MILD_DX, B.INJURY_DX, B.WAIT_DX, B.TREATMENTS):
        assert not set(table["train"]) & set(table["test"])
    letters = {r["prompt"] for r in data["train"]} | {r["prompt"] for r in data["dev"]}
    assert not letters & {r["prompt"] for r in data["test_hard"]}
    train_reasons = {r["meta"]["sentence"] for r in data["train"] + data["dev"]}
    assert not train_reasons & {r["meta"]["sentence"] for r in data["test_hard"]}
    # No run of eight words from a deciding sentence or clause in the test set appears in training.
    seen = set().union(*(shingles(r["prompt"]) for r in data["train"] + data["dev"]))
    for r in data["test_hard"]:
        gold = json.loads(r["completion"])
        for k in ("rejection_reason_quote", "clause_cited"):
            assert not shingles(gold[k] or "") & seen, gold[k]


def test_no_overlap_with_the_older_test_set(data):
    old = set().union(*(shingles(letter, 12) for letter, _ in load_gold(ROOT / "eval/test_v1_held_out.jsonl")))
    for r in data["train"]:
        assert not shingles(r["prompt"], 12) & old


def test_missing_facts_are_null_not_guessed(data):
    for r in data["train"] + data["test_hard"]:
        gold, flat = json.loads(r["completion"]), re.sub(r"\s+", " ", r["prompt"])
        if gold["diagnosis"] is None:
            for table in (B.GENERAL_DX, B.MILD_DX, B.INJURY_DX):
                assert not any(dx in flat for split in table.values() for dx in split)
        else:
            assert gold["diagnosis"].lower() in flat.lower()
        if gold["claim_type"] is None:
            assert not re.search(r"cashless|reimbursement \(|part settlement|SETTLED IN PART", flat)


def test_upload_file_uses_the_serving_prompt(data):
    from run_model import instructed
    for up, r in zip(data["train_upload"], data["train"]):
        assert set(up) == {"prompt", "completion"}
        assert up["prompt"] == instructed(r["prompt"]) and up["completion"] == r["completion"]


def test_compare_runs():
    assert compare_runs.mcnemar(0, 3) == 0.25
    assert compare_runs.mcnemar(0, 6) < 0.05 < compare_runs.mcnemar(0, 5)
    assert compare_runs.holm([0.01, 0.04, 0.5]) == [0.03, 0.08, 0.5]
    gold = {f: "some long value" for f in compare_runs.FIELDS} | {"claim_amount_inr": 5}
    rows = [("letter", gold)] * 2
    longer = gold | {"rejection_reason_quote": "xx some long value and the rest of the letter"}
    by = {r["field"]: r for r in compare_runs.compare(rows, [gold, gold], [gold, longer])}
    assert by["rejection_reason_quote"]["only_first"] == 0
    assert by["rejection_reason_quote (exact)"]["only_first"] == 1
    with pytest.raises(ValueError):
        compare_runs.compare(rows, [gold], [gold, gold])


def test_v2_rows_are_brought_to_the_v3_rules():
    from tools.dataset_v3.combine import convert, runs
    letter = ("Asha Health Insurance\nClaim No: AH/77\nYour claim of Rs 70,000 was reviewed. The policy lapsed before you were "
              "admitted. Clause 1.1: 'Cover ends when the premium is unpaid.'")
    gold = {"insurer_name": "Asha Health Insurance", "policy_number": "AH/77", "policy_inception_date": None,
            "claim_type": "reimbursement", "claim_amount_inr": 70000, "admission_date": None, "discharge_date": None,
            "diagnosis": None, "rejection_ground": "policy_not_in_force", "clause_cited": "Clause 1.1: 'Cover ends when the premium is unpaid.'",
            "rejection_reason_quote": "The policy lapsed before you were admitted."}
    row, why = convert({"prompt": letter, "completion": json.dumps(gold)}, set())
    out = json.loads(row["completion"])
    assert why is None and out["policy_number"] is None and out["claim_type"] is None and row["prompt"].endswith(letter)
    short = dict(gold, clause_cited="Cover ends when the premium is unpaid.")
    widened = json.loads(convert({"prompt": letter, "completion": short}, set())[0]["completion"])["clause_cited"]
    assert widened == gold["clause_cited"]
    assert convert({"prompt": letter, "completion": gold}, runs(letter))[1] == "overlaps a test letter"
