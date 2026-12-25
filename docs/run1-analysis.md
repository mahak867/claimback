# Why run 1 did not beat the untuned model

**Short answer: we can't say it lost.** The gap (90.8% against 92.4%) is well inside what luck gives on 60 letters. We also can't say it won. Fine-tuning has not shown a gain yet.

## What the numbers show

The predictions from run 1 were not saved in this repo, so only the published totals can be compared. The other fields can't be split out until both models are run again.

| Measure, 60 letters | Untuned | Tuned | Range the tuned score could really be (95%) | Best possible p-value for the gap |
| --- | --- | --- | --- | --- |
| Exact reason sentence | 46 | 43 | 59% to 82% | 0.25 |
| Clause cited | 49 | 48 | 68% to 89% | 1.0 |
| Rejection reason | 55 | 55 | 82% to 96% | no gap |

"Best possible" assumes the two models disagreed as one-sidedly as the totals allow. A gap needs at least six letters won by one model and none by the other before p drops below 0.05. To see a true 5-point gap on one field takes roughly 310 to 470 letters, and 3 points takes about 870.

## What is wrong with the old test letters

Counted over the 60-letter sample and the full 401 held-out v1 letters:

| Problem | 60 | 401 |
| --- | --- | --- |
| `claim_type` is labelled although the letter never says it | 53% | 64% |
| `policy_number` is really a claim or reference number | 17% | 31% |
| The label's own name is printed in the letter | 23% | 11% |
| The reason sentence is announced ("the reason is...") | 42% | 22% |
| The clause label includes the clause's number; elsewhere the number is printed but left out | 8% | 9.5% |

No Tamil or Hindi letter there has a labelled reason sentence. A model that learned to answer null when a letter says nothing would lose marks on this set.

## Likely causes (guesses, not shown)

- Run 1 trained for 1 epoch, 21 steps, at a learning rate of 3e-5. We had asked for 2 epochs, 5e-5 and rank 32; the platform chose otherwise.
- v2 letters are short (median 45 words), so there was little to learn that the base model could not already do.
- It was trained on the bare letter but tested with a long instruction in front.
- The base model is already strong on simple letters.

## What changes

1. New training and test letters: [dataset-v3.md](dataset-v3.md).
2. Training and testing use the same prompt.
3. Predictions are saved, and [`tools/compare_runs.py`](../tools/compare_runs.py) reports ranges and a paired test, corrected for looking at many fields.
4. **Score the untuned model on the new test first.** If it already does well there, fine-tuning is the wrong thing to spend the finals on.
