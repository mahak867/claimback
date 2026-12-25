"""Run a deployed ClaimBack model over test letters and save its answers for eval_extraction.py.

Works with any OpenAI-compatible chat endpoint (Together AI, vLLM, Ollama, and similar hosts
of open models). Settings come from the environment:
  CLAIMBACK_BASE_URL   e.g. https://api.together.xyz/v1  or  http://localhost:11434/v1
  CLAIMBACK_MODEL      the deployed model's name
  CLAIMBACK_API_KEY    the key, if the host needs one

Usage:
  python tools/run_model.py test.jsonl predictions.jsonl
  python tools/eval_extraction.py test.jsonl predictions.jsonl
"""
import json
import os
import sys
import urllib.request

FIELDS = ["insurer_name", "policy_number", "policy_inception_date", "claim_type", "claim_amount_inr",
          "admission_date", "discharge_date", "diagnosis", "rejection_ground", "clause_cited",
          "rejection_reason_quote"]
IN_KEYS = ("input", "prompt", "enhanced_prompt")
SYSTEM = ("Read the Indian health insurance claim rejection letter and return only a JSON object with these keys: "
          + ", ".join(FIELDS) + ". Use null for facts the letter does not state. Dates as YYYY-MM-DD. "
          "claim_amount_inr is an integer. claim_type is one of: cashless, reimbursement, partial_settlement. "
          "rejection_ground is one of: non_disclosure_proposal, pre_existing_disease, waiting_period, "
          "hospitalisation_not_justified, treatment_not_covered, amount_limited, documents_not_submitted, "
          "policy_not_in_force, excluded_by_clause, fraud_misrepresentation. "
          "clause_cited and rejection_reason_quote must be copied character for character from the letter.")


def parse_answer(text: str) -> dict:
    text = text or ""
    try:  # read the first JSON object only, so anything a model adds after it can't spoil the answer
        out = json.JSONDecoder().raw_decode(text, text.index("{"))[0] if "{" in text else {}
    except json.JSONDecodeError:
        out = {}
    return {k: out.get(k) for k in FIELDS} if isinstance(out, dict) else {k: None for k in FIELDS}


# The labelling rules of dataset v3, spelled out so an untuned model is judged on the same rules.
RULES = ("policy_number is the policy's own number, never a claim, file or intimation number. claim_type is null unless the "
         "letter names it. claim_amount_inr is the amount claimed, not the sum insured or the amount paid. "
         "policy_inception_date is when cover first began, not the last renewal. clause_cited is the clause number together "
         "with its quoted wording when the letter prints both, or the number alone. rejection_reason_quote is the one full "
         "sentence that states why the claim failed, not the sentence that only says it failed.")


def instructed(letter: str) -> str:
    """Instruction, rules and letter in one user message: the exact prompt used in the v3 training file."""
    return f"{SYSTEM} {RULES}\n\nLetter:\n{letter}"


def chat(letter: str) -> list[dict]:
    """Ask a model the way it was trained. CLAIMBACK_SYSTEM_PROMPT: unset = the letter alone (run 1's training
    format); 1 = instruction as a system message; user = instruction and letter in one message (v3 format)."""
    mode = os.environ.get("CLAIMBACK_SYSTEM_PROMPT")
    if mode == "user":
        return [{"role": "user", "content": instructed(letter)}]
    messages = [{"role": "user", "content": letter}]
    return [{"role": "system", "content": SYSTEM}] + messages if mode == "1" else messages


def ask(letter: str) -> str:
    messages = chat(letter)
    body = json.dumps({"model": os.environ["CLAIMBACK_MODEL"], "temperature": 0, "messages": messages})
    req = urllib.request.Request(os.environ["CLAIMBACK_BASE_URL"].rstrip("/") + "/chat/completions",
                                 data=body.encode(), headers={"Content-Type": "application/json"})
    if os.environ.get("CLAIMBACK_API_KEY"):
        req.add_header("Authorization", "Bearer " + os.environ["CLAIMBACK_API_KEY"])
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["choices"][0]["message"]["content"]


def main(test_path, out_path):
    rows = [json.loads(l) for l in open(test_path, encoding="utf-8")]
    with open(out_path, "w", encoding="utf-8") as f:
        for i, r in enumerate(rows, 1):
            letter = next(r[k] for k in IN_KEYS if k in r)
            f.write(json.dumps(parse_answer(ask(letter)), ensure_ascii=False) + "\n")
            print(f"\r{i}/{len(rows)}", end="", flush=True)
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
