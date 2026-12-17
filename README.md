[▶ Try the interactive CreditPilot Planning Lab](https://makamsrujan.github.io/creditpilot-ai/) — a deterministic cost comparison demo. [Try the experimental Adaption-trained AI demo](https://huggingface.co/spaces/Maestro948/creditpilot-ai-lab) (hosted separately on free ZeroGPU).

# CreditPilot AI

**Plan smarter. Preserve the requirements. Make the cost visible.**

CreditPilot explores AI-assisted task planning around budgets, credits, deadlines and mandatory requirements. It is an experimental prototype for the Adaptive Intelligence Challenge.

[Model weights on Hugging Face](https://huggingface.co/Maestro948/creditpilot-experimental-lora) · [Model on Kaggle](https://www.kaggle.com/models/srujansreekanthmakam/creditpilot-experimental-lora) · [Challenge](https://hackculture.io/hackathons/adaptive-intelligence-challenge)

## What it aims to do

- Compare feasible AI and conventional workflows using supplied prices and capabilities.
- Preserve mandatory tools and real human reviews where required.
- Flag unknown costs instead of inventing prices, and retain completed work when replanning.

These are design goals, not verified guarantees. The model is advisory and does not enforce spending limits.

## What is available

This repository contains the project specification, a 10-example training candidate and a draft CreditBench. The released LoRA adapter and tokenizer are hosted on Hugging Face and Kaggle, not in this repository. The adapter was trained on Adaption AutoScientist using a 1,000-row augmented dataset. Its configuration names `togethercomputer/gpt-oss-20b-bf16` as the separate base model; the exact original base is unavailable at that path. The experimental demo loads the adapter on the quantized `openai/gpt-oss-20b` base; one budget arithmetic smoke test succeeded, but equivalence to the original base and model reliability are not established. The adapter is Apache 2.0.

## Evaluation and limitations

Adaption displays a dataset-derived win-rate chart of 70% adapted versus 30% base. Its prompts, sample size and judging have not been independently verified. CreditBench has not been run. The training data contains synthetic and unrelated examples, and inspected rows include errors. The full dataset is not audited. Verify all costs, requirements and outputs independently.

The candidate data has not been used for the public adapter. Full reproduction also needs the exact original training data, split, software versions, evaluation prompts and random seeds, which are not all verified.

## Submission and reproducibility

See [submission brief](SUBMISSION.md) and [evaluation protocol](EVALUATION_PROTOCOL.md). The [CreditBench runner](evaluate_creditbench.py) performs conservative heuristic screening on saved base/adapted model outputs; it does not run inference or establish a model win rate. Independent results are still pending.
