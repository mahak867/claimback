# AI Vibeathon 2026: Round 1 submission (Problem Statement & Idea)

Ready-to-paste text for the Unstop form. Round 1 closes **13 Dec 2026, 11:59 PM IST**.

**Team:** Mahak Fahad, Roshini R
**Project:** ClaimBack
**Track:** Open Innovation (an open-weight model, Qwen3.5-4B fine-tuned with LoRA on Adaption, is at the core and can run on a single GPU we host)
**Repository:** https://github.com/mahak867/claimback
**Live prototype:** https://claimback-eight.vercel.app

## Problem statement (about 120 words)

When an Indian health insurer rejects a claim, the family gets a letter that cites clauses in legal English and a policy of 40+ pages. Indian insurers disallowed or rejected about ₹26,038 crore of health claims in FY24, and about 1 in 12 health claims in FY25. In an open analysis of 3,831 published Insurance Ombudsman rulings on rejected claims, 47% of policyholders got money back. Yet most families never appeal: they do not know which IRDAI rule protects them, the deadlines are confusing, and recovery firms charge 15 to 18% of the claim. The people hit hardest are those who read English least.

## Proposed solution (about 200 words)

ClaimBack is a free AI agent that turns a rejection letter into a cited appeal, in English, Tamil or Hindi.

1. **Read the letter.** Our own open model (Qwen3.5-4B, fine-tuned on Adaption) extracts the rejection reason, the exact sentence and the clause the insurer relied on.
2. **Check it against the law.** A rules engine in plain Python applies the confirmed IRDAI rules (60-month moratorium, 36-month waiting-period cap, insurer must collect documents, rejection must cite specific terms), each tied to its clause.
3. **Show precedent.** It finds past Ombudsman awards on the same rejection reason and states their outcomes.
4. **Write the appeal.** It drafts a grievance letter in the patient's voice. The letter cannot be downloaded while any quote is not found word for word in its source.
5. **Track deadlines.** Insurer (14 days), Bima Bharosa, then the free Ombudsman, with a calendar export.

**Why it is trustworthy:** legal limits live in tested code, not in the model; every citation is verified; the model is open and small enough to keep patient documents on our own server.

## What already works (evidence for the shortlist)

- Live prototype: paste or upload any rejection letter; the rules engine runs in the browser and drafts the grievance; nothing is uploaded.
- Fine-tuned model, run 1 on 60 held-out letters: **90.8% of fields right vs 66.4% for rules**, rejection reason **0.918 macro-F1 vs 0.798** for a trained classifier, and **no invented quotes**.
- Training data built with Adaption: dataset v2, 96% usable rows after our validator.
- 47 Python tests, browser tests and a WCAG 2.2 AA accessibility audit run on every push.

## Plan for the 24-hour round

1. Serve the fine-tuned model behind an endpoint and wire it into the web app (extraction step).
2. Agent loop: model ↔ rules engine ↔ retrieval over IRDAI circulars and the user's policy.
3. Precedent retrieval over Ombudsman awards, shown beside the verdict.
4. Letter generation in English, Tamil and Hindi, blocked until every citation verifies.
5. Run 2 of fine-tuning (3 epochs) aimed at the hardest field, the exact reason sentence.

## How we differ from similar projects

About 20 open projects on GitHub also help with rejected Indian health claims (for example Kavach, ClaimVani, Bima Nyay, Bima Claim Saathi and ClauseWise). Most send the documents to a hosted AI API such as Gemini or Groq. ClaimBack is built on an open model we fine-tuned ourselves on Adaption, with held-out results published in the repository; it keeps the legal limits in tested code tied to IRDAI clauses; it blocks the letter until every quote is found word for word; it works in Tamil and Hindi; and today's live checker reads the letter in the browser without uploading it.
