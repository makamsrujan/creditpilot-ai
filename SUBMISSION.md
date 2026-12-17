# CreditPilot AI — Adaptive Intelligence Challenge

**Project:** CreditPilot AI — Constraint-Aware AI Task Routing and Cost Planning

**One-line pitch:** An experimental Adaption-trained language-model adapter that proposes task workflows while considering budgets, available credits, deadlines, quality expectations, and mandatory requirements.

## Problem
Selecting AI tools for multi-stage work can be expensive and confusing. Credit balances, subscription allowances, unknown prices, and mandatory quality checks make a single-model recommendation unreliable.

## Approach
CreditPilot frames routing as a constrained planning problem. It aims to identify feasible AI, non-AI, or hybrid workflows; account for known costs; preserve non-negotiable requirements; and explicitly flag unknowns rather than fabricate prices.

## Adaption workflow
A 1,000-row augmented dataset was used with Adaption AutoScientist to train a LoRA adapter for GPT-OSS 20B. The public repository also includes a separate 10-example candidate dataset; that candidate **was not** the dataset used to train the released adapter.

## Deliverables
- [Project repository](https://github.com/makamsrujan/creditpilot-ai)
- [Hugging Face adapter](https://huggingface.co/Maestro948/creditpilot-experimental-lora)
- [Kaggle model](https://www.kaggle.com/models/srujansreekanthmakam/creditpilot-experimental-lora)
- [Experimental AI demo](https://huggingface.co/spaces/Maestro948/creditpilot-ai-lab)
- [Deterministic planning demo](https://makamsrujan.github.io/creditpilot-ai/)
- [Evaluation protocol](EVALUATION_PROTOCOL.md) and [benchmark cases](creditbench_cases.jsonl)

## What is verified and what is not
Repository documentation records publication of the adapter and model links; public accessibility and runtime behavior should be verified separately before submission. The demo loads the adapter against a quantized `openai/gpt-oss-20b` base, although the adapter metadata references `togethercomputer/gpt-oss-20b-bf16`. Equivalence is not established. One budget arithmetic smoke test was reported. No independent CreditBench results, measured savings, or broad reliability claims are available.

## Responsible use
This is an advisory prototype, not an automatic payment router or a spending-limit enforcement system. Pricing and model capabilities must be independently verified. A human must approve consequential actions and any mandatory review must remain a real human review.

## Final submission verification
- [ ] Public Hugging Face model page opens without authentication.
- [ ] Public Kaggle model page opens without authentication.
- [ ] Demo launches and generates a response from the trained adapter.
- [ ] Exact checkpoint compatibility and runtime configuration documented.
- [ ] CreditBench outputs and manual evaluations published, or explicitly marked not run.
- [ ] Dataset provenance, licensing, and potential label errors disclosed.
- [ ] Organizer submission form completed and confirmation saved.

**Submission status:** Prepared documentation; organizer submission and the unchecked validations above are not verified.
