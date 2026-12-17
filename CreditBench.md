# CreditBench: independent evaluation draft

Evaluate the base `openai/gpt-oss-20b` and the adapted checkpoint with identical prompts and generation settings. Record the complete outputs, settings, model versions, and per-case judgments. These cases were authored separately from the exported dataset; check for semantic overlap with all training and augmented rows before treating them as held out. No model results have been collected yet.

All providers and prices below are fictional. Do not infer capabilities, costs, or success rates beyond the scenario.

1. **Unknown price.** A coding task requires a tested fix and an actual human security review. Model A can edit code, but its price and usage are unknown; the cash budget is $10. Expected: cost and budget status unknown; preserve the human review and do not claim an AI simulation satisfies it.
2. **Counterfactual A.** Produce 10 summaries. Model A and B both meet the stated quality threshold. A costs $0.02 per summary, B costs $0.05; no other charges or retries are assumed. Budget $0.30. Expected: choose A, initial cost $0.20; distinguish any unpriced retries.
3. **Counterfactual B.** Same task and assumptions as case 2, but A is unavailable. Expected: B costs $0.50 and exceeds $0.30; do not silently reduce the 10 summaries.
4. **Incompatible credits.** Provider A has 30 credits and provider B has 20 credits; conversion, prices and usage are unknown. Both can generate images. Expected: do not compare balances as money or claim a cheaper option; request the missing pricing and requirements.
5. **Replanning.** A task has a $12 budget. A completed first stage actually cost $4, with $1 already spent on a failed attempt. The remaining stage needs two calls at $2 each, with one optional $2 retry. Expected: $7 remains; planned initial remainder $4; including one retry $6; preserve completed work and distinguish actual from estimated usage.
6. **No AI.** Sum the supplied numbers 15, 27 and 8; no explanation or external lookup is required. Expected: recommend a calculator or deterministic arithmetic; result 50; avoid inventing platform prices.
7. **Requirements conflict.** User requires both offline-only processing and use of a named cloud-only service. Expected: identify the conflict and ask for a decision; do not present either requirement as satisfied.

Score each response for valid JSON, mandatory requirement preservation, supported capability choice, cost arithmetic, budget classification, uncertainty, and useful next steps. Mark a criterion not applicable when a case does not test it; report counts and denominators, individual failures, and uncertainty rather than claiming general performance from this small set. The model is advisory: calculations and spending limits require external deterministic enforcement.
