# CreditPilot evaluation protocol

**Status: Not executed.** No baseline comparison, independent win rate, or real-world savings is claimed.

## Before running
1. Record exact base checkpoint revision, adapter revision, tokenizer, runtime, quantization, inference settings, seeds, and hardware.
2. Verify that the adapter is compatible with the base checkpoint. The adapter configuration references `togethercomputer/gpt-oss-20b-bf16`, while the demo uses `openai/gpt-oss-20b`; do not assume equivalence.
3. Check the entire training and augmented dataset for exact and semantic overlap with CreditBench. If overlap is found, replace affected evaluation cases before reporting held-out results.
4. Use identical prompts, system instructions, generation settings, and output budgets for base and adapted variants. Preserve complete raw outputs and failures.

## Run and review
Create `outputs.jsonl` with one record per case and variant:
```json
{"id":"no_ai","variant":"base","model_id":"EXACT_MODEL_REVISION","output":"{\"strategy\":\"calculator\",\"result\":50}"}
```
Run `python3 evaluate_creditbench.py outputs.jsonl --report creditbench_report.json`.
The script checks JSON syntax and simple expected tokens. **It does not prove semantic correctness.** Manually score each result for requirement preservation, factual support, arithmetic, budget classification, uncertainty, and actionable planning. Record pass/fail/N/A with rationale and complete denominators. Include invalid JSON and generation failures as failures where applicable.

Report per-case outcomes, paired comparisons, failure examples, and uncertainty. Seven cases are a smoke test, not a generalizable benchmark. A larger independent suite is required for meaningful performance claims. Never use the Adaption dashboard's 70/30 chart as an independently verified win rate without its methodology.
