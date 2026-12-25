import json
import subprocess
import sys

from claimback.extract_baseline import extract

LETTER = """Kaveri Health Insurance Ltd.
Reimbursement claim decision
Date: 24/06/2026
Policy No: KHI/MDU/2023/77104
We refer to your claim for Rs. 1,38,000 towards Diabetic Foot Ulcer Surgery at City Hospital from 10/06/2026 to 16/06/2026.
The claim is not admissible as Diabetes Mellitus is a pre-existing disease and the 48-month waiting period under Clause 4.2 of the policy has not been completed."""


def test_baseline_extracts_core_fields():
    out = extract(LETTER)
    assert out["policy_number"] == "KHI/MDU/2023/77104"
    assert out["claim_amount_inr"] == 138000
    assert out["admission_date"] == "2026-06-10"
    assert out["rejection_ground"] == "waiting_period"
    assert out["clause_cited"] == "Clause 4.2"
    assert out["rejection_reason_quote"].startswith("The claim is not admissible")


def test_lakh_amounts():
    assert extract("We refer to your claim of ₹2.47 lakh.")["claim_amount_inr"] == 247000


def _gold(tmp_path):
    gold = {"insurer_name": "Kaveri Health Insurance Ltd.", "policy_number": "KHI/MDU/2023/77104",
            "policy_inception_date": None, "claim_type": "reimbursement", "claim_amount_inr": 138000,
            "admission_date": "2026-06-10", "discharge_date": "2026-06-16", "diagnosis": "Diabetic Foot Ulcer Surgery",
            "rejection_ground": "waiting_period", "clause_cited": "Clause 4.2",
            "rejection_reason_quote": "The claim is not admissible as Diabetes Mellitus is a pre-existing disease"}
    f = tmp_path / "gold.jsonl"
    f.write_text(json.dumps({"prompt": LETTER, "completion": json.dumps(gold)}) + "\n", encoding="utf-8")
    return f, gold


def test_evaluator_scores_perfect_predictions(tmp_path):
    f, gold = _gold(tmp_path)
    p = tmp_path / "pred.jsonl"
    p.write_text(json.dumps(gold) + "\n", encoding="utf-8")
    out = subprocess.run([sys.executable, "tools/eval_extraction.py", str(f), str(p)],
                         capture_output=True, text=True, check=True).stdout
    assert "mean field accuracy      100.0%" in out and "quotes found verbatim    100.0%" in out


def test_prepare_training_dedupes_and_splits(tmp_path):
    f, _ = _gold(tmp_path)
    out = subprocess.run([sys.executable, "tools/prepare_training.py", str(tmp_path / "split"), str(f), str(f)],
                         capture_output=True, text=True, check=True).stdout
    assert out.startswith("1 unique rows")
    assert (tmp_path / "split" / "train.jsonl").read_text(encoding="utf-8").count("\n") == 1


def test_run_model_parses_answers_safely():
    sys.path.insert(0, "tools")
    from run_model import FIELDS, parse_answer
    assert parse_answer('Here you go: {"rejection_ground": "waiting_period", "extra": 1}')["rejection_ground"] == "waiting_period"
    assert set(parse_answer("no json at all")) == set(FIELDS)
    assert parse_answer("[1, 2]")["insurer_name"] is None


def test_find_adapter_handles_nested_tarball(tmp_path):
    sys.path.insert(0, "tools")
    from run_local_adapter import find_adapter
    (tmp_path / "out" / "best").mkdir(parents=True)
    (tmp_path / "out" / "best" / "adapter_config.json").write_text("{}")
    assert find_adapter(tmp_path).name == "best"


def test_held_out_set_is_disjoint_from_training_style_inputs():
    rows = [json.loads(l) for l in open("eval/test_v1_held_out.jsonl", encoding="utf-8")]
    assert len(rows) == 401 and all("enhanced_prompt" in r for r in rows)


def test_model_answer_with_text_after_it():
    from run_model import parse_answer
    assert parse_answer('{"diagnosis": "dengue"}\nuser\n{"x": 1}')["diagnosis"] == "dengue"
    assert parse_answer('{"diagnosis": "den')["diagnosis"] is None


def test_unfinished_run_is_scored_on_its_own_letters(tmp_path):
    gold = [{"prompt": f"letter {i}", "completion": json.dumps({"diagnosis": f"d{i}"})} for i in range(4)]
    g, p = tmp_path / "g.jsonl", tmp_path / "p.jsonl"
    g.write_text("\n".join(map(json.dumps, gold)))
    p.write_text("\n".join(json.dumps({"diagnosis": f"d{i}"}) for i in range(2)))
    out = subprocess.run([sys.executable, "tools/eval_extraction.py", str(g), str(p)], capture_output=True, text=True)
    assert "Only 2 of 4" in out.stdout and "mean field accuracy      100.0%" in out.stdout, out.stdout + out.stderr
