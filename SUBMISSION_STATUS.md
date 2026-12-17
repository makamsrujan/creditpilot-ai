# Submission verification record

**Status: Prepared, not yet externally verified or submitted.**

## Repository deliverables
- Project specification, seven benchmark cases, evaluation protocol and scoring utility.
- Deterministic planning demo linked in README.
- Experimental adapter demo and model URLs documented in README.
- Automated evaluation unit tests and GitHub Actions workflow.

## Final checks
1. Confirm Hugging Face adapter is public and includes model card, license, adapter config and weights.
2. Confirm Kaggle model is public and downloadable.
3. Launch Hugging Face Space, run an end-to-end example and record exact model revision, generation settings and raw output.
4. Verify base compatibility: adapter metadata references `togethercomputer/gpt-oss-20b-bf16`, demo uses `openai/gpt-oss-20b`.
5. Run base and adapted models with identical CreditBench prompts and settings; manually score outputs and publish results with denominators.
6. Check the full training dataset for benchmark leakage and disclose synthetic or erroneous labels.
7. Submit the HackCulture project form and retain confirmation.

## Claims not yet substantiated
- Proven cost savings or general performance improvements.
- Reliable autonomous execution or enforced spending limits.
- Independently verified 70% benchmark win rate.
- Equivalence between original training base and demo inference base.
