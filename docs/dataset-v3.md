# Dataset v3

Harder synthetic rejection letters, aimed at the two fields that matter most for an appeal: the clause and the exact reason sentence. **Every letter is synthetic.** Names, insurers and numbers are invented, and every row says so in `meta`.

| Set | Rows | Where | Languages |
| --- | --- | --- | --- |
| Train | 1,500 | generated | 902 English, 598 with Tamil or Hindi |
| Dev | 100 | generated | mixed |
| Test | 300 | [`eval/test_v3_hard.jsonl`](../eval/test_v3_hard.jsonl) | 182 English, 118 with Tamil or Hindi |

```bash
python tools/dataset_v3/make.py data/v3
python -m pytest -q tests/test_dataset_v3.py
```

The generator is seeded, so it always writes the same files. `train_upload.jsonl` has `prompt` and `completion` columns, ready to upload.

## Label rules

- `clause_cited` and `rejection_reason_quote` are copied character for character.
- The clause is the number together with its quoted wording when both are printed, or the number alone.
- The quote is the one full sentence that says why the claim failed, not the one that only says it failed.
- `policy_number` is never a claim, file or intimation number.
- `claim_type` is null unless the letter names it. The amount is the amount claimed, not the sum insured or the amount paid.
- `policy_inception_date` is when cover first began, not the last renewal.

## What makes it harder

Median length is 123 words in training and 151 in the test. Letters hold decoy clauses and sentences, several dates and amounts, scan noise, forwarded emails, chats, and Tamil or Hindi with English mixed in. The test uses different layouts and different sentences from training.

| Rules only, no model | Old 401 letters | New test |
| --- | --- | --- |
| Mean of 11 fields | 64.5% | 47.8% |
| Rejection reason | 79.6% | 1.7% |
| Exact reason sentence | 7.7% | 0.3% |

A word-count classifier trained on v3 gets 0.99 macro-F1 on dev and 0.40 on the test, so memorising the training phrases does not pass the test.

## What is checked on every row

Tests fail if a quote or clause is not word for word in its letter, a stated fact is missing, a null fact is actually stated, a label is not allowed, or the committed test differs from what the generator writes. Train and test share no reason or clause wording (no run of 8 words), and training shares no run of 12 words with the old held-out letters.

## Limits

- **No model has been run on it yet.** Only the rules and a word-count classifier have.
- Letters come from templates: 140 different reason sentences in training and 100 in the test. A high score here is not proof of reading real letters.
- **Tamil and Hindi have not been checked by a fluent reader.** Every sentence is listed with its meaning in [dataset-v3-language-review.csv](dataset-v3-language-review.csv). Until someone has read it, don't quote a Tamil or Hindi score.
- The illness and treatment hint at the reason: with the reason and clause removed, a word-count classifier still gets 23% on the test (10% would be chance).
- A classifier trained on v3 alone does slightly worse on the old letters than one trained on v2 (0.72 against 0.81), so the plan is to train on the clean v2 rows and v3 together.

## Real decisions

We looked for published awards to use as a harder test and added none.

- The Council for Insurance Ombudsmen's site terms bar copying without permission, so its awards are not stored here or used for training.
- No openly licensed set of Indian health claim decisions turned up on Hugging Face. One set of Indian judgments is behind an access form and its licence is unchecked.
- [Alei](https://github.com/Ashmit-rai17/alei) shares three redacted samples under MIT, mostly life insurance. Too few to score on.

The best real test we can get before the finals is 10 to 20 of our own or friends' letters, with their permission and with names, numbers and addresses removed.

## Run 2 settings

| Setting | Run 1 (actual) | Run 2 (planned) |
| --- | --- | --- |
| Rows | 1,000 v2 | up to 958 clean v2 plus 1,500 v3 |
| Epochs | 1 | 3 |
| Learning rate | 3e-5 | 1e-4 |
| LoRA rank / alpha / dropout | 16 / 32 / 0.1 | 32 / 64 / 0.05 |
| Prompt | letter alone | instruction and letter, as in `train_upload.jsonl` |

Export v2 from Adaption, then join the two sets. This also brings the v2 labels in line with the rules above and drops rows it can't repair, so fewer than 958 may survive:

```bash
python tools/dataset_v3/combine.py v2_export.jsonl data/v3/train_upload.jsonl data/v3/run2_upload.jsonl
```

This step has been tried on v1 letters only, because v2 is not in this repo. Upload the result as raw data, with no rewriting and no added rows: rewriting could break the word-for-word quotes. Epochs and learning rate are our choice, not tuned values. Read the settings the platform actually used afterwards, because run 1's differed from the request.

**Before paying for run 2**, score the untuned model with [`eval/untuned_check.ipynb`](../eval/untuned_check.ipynb) on a free Colab GPU. If it already gets 90% on the clause and the exact reason sentence, skip run 2.

Afterwards, score both models the same way:

```bash
export CLAIMBACK_SYSTEM_PROMPT=user
mkdir -p eval/run2
python tools/run_local_adapter.py none eval/test_v3_hard.jsonl eval/run2/base.jsonl
python tools/run_local_adapter.py adapter eval/test_v3_hard.jsonl eval/run2/tuned.jsonl
python tools/compare_runs.py eval/test_v3_hard.jsonl eval/run2/base.jsonl eval/run2/tuned.jsonl
```

Commit both prediction files. Use the tuned model only if it wins. If it doesn't, ship the untuned open model and say so.
