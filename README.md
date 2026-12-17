---
license: apache-2.0
base_model: togethercomputer/gpt-oss-20b-bf16
library_name: peft
---
# CreditPilot AI

**Plan smarter. Preserve the requirements. Make the cost visible.**

CreditPilot is an experimental AI task-planning adapter built for the Adaptive Intelligence Challenge. It explores how to choose and organize AI-assisted and conventional work when budgets, credits, deadlines, quality expectations, and mandatory requirements matter.

[Explore on Kaggle](https://www.kaggle.com/models/srujansreekanthmakam/creditpilot-experimental-lora) · [Challenge](https://hackculture.io/hackathons/adaptive-intelligence-challenge)

## The idea

A useful plan should identify what the user needs, explain which tools could do the job, estimate incremental costs only when the inputs support them, and flag missing information. It should preserve mandatory requirements, consider non-AI options, and replan after real usage or failure. These are **design goals**, not verified guarantees of the current adapter.

| Question | CreditPilot's intended response |
| --- | --- |
| Can the work fit the budget? | Show an estimate based on supplied rates; say unknown when essential costs are missing. |
| Can I switch a required tool? | Preserve mandatory requirements or ask for authorization to change them. |
| What if part of the work is already done? | Keep completed work and plan the remaining stages. |
| Do I need AI at all? | Consider a conventional or hybrid approach when appropriate. |

## What is released

This repository contains a **LoRA adapter**, not a standalone model or a finished application. It was trained with Adaption AutoScientist as `adaption_gpt_oss_20b_ai_orchestration_plans_de96e45e`. The export identifies `togethercomputer/gpt-oss-20b-bf16` as the base, which must be obtained separately; its availability and compatibility have not been verified. The adapter uses rank 64, alpha 128, dropout 0.05, eight epochs and learning rate 0.00015. The adapter is released under Apache 2.0.

## Evaluation and limitations

Adaption's dashboard reports a **70% adapted vs 30% base** win-rate chart on its dataset-derived evaluation. The sample size, prompts, judging rubric and uncertainty have not been independently verified. This is not a CreditBench result, a measured saving, or proof of real-world reliability. CreditBench is a draft and has not yet been run.

The 1,000-row augmented training dataset includes general-purpose and synthetic examples. Inspection found unrelated examples and an example that substituted a mandatory model. The full dataset has not been independently audited. Outputs may contain incorrect costs, unsupported recommendations or missing requirements. **Verify all prices, arithmetic, tool capabilities and results; do not use the model to enforce spending limits.**

## Reproducibility

The checkpoint and tokenizer files are included. Full reproduction additionally requires the exact training data, split, software versions, evaluation prompts and random seeds, which have not all been verified. A smaller reviewed candidate is being prepared but was not used to train this released checkpoint.
