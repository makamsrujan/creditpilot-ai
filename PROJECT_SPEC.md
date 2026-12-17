# CreditPilot: model and system specification

CreditPilot helps a user plan a task across available AI and conventional tools, seeking the lowest reasonable total cost of an acceptable outcome while preserving mandatory requirements. The hackathon model is a text-based planner; live provider integrations, real-time price collection, execution, and hard spending enforcement are separate system components and must not be claimed unless implemented.

## Inputs

Accept the user's objective; mandatory requirements and optional preferences; quality threshold; deadline; existing context and completed work; candidate platforms, models, modalities and verified or user-supplied capabilities; prices and units; subscriptions, allowances, credits and their conversion rules; additional budget; and actual usage or failure feedback. A field may be missing. Distinguish current observed information, user-supplied assumptions and fictional benchmark data. Do not embed changing price tables in model weights as current facts.

## Planning behaviour

1. Extract capabilities, deliverables, constraints and dependencies. Identify conflicting requirements and ask a targeted question when no compliant plan is supported.
2. Separate eligible and unavailable tools. Avoid unsupported claims of comparative model superiority; use only supplied capability evidence, or describe uncertainty and request it.
3. Consider non-AI or hybrid approaches, existing subscriptions and completed work. Preserve scarce resources and avoid repeating successful stages.
4. Compare feasible economy, balanced and quality-focused plans when the inputs justify it. Estimate incremental cost by stage and account for input, output, tools, retries, testing and other supplied charges. Do not add incompatible credit units without a conversion. Distinguish sunk subscription costs and incremental charges.
5. Use only supplied rates, usage and conversion information for numbers. Use null when missing. Calculate expected cost per success only if an appropriate success rate and assumptions are supplied. Neither budget compliance nor task success is guaranteed by an estimate.
6. Produce stage-specific prompts preserving the objective, context, output format, constraints, mandatory requirements and acceptance criteria. Supply a requirement-to-stage map, checkpoints and stopping conditions. Clearly label budget guidance as advisory unless an external mechanism enforces it.
7. When given actual consumption or a failed attempt, update the remaining wallet and budget, retain completed work, and replan the unfinished stages. Record assumptions and uncertainty. Never silently drop a mandatory requirement to lower cost; identify infeasibility or request an authorized change.

## Output contract

Return valid JSON with task complexity, required capabilities, strategy and selected platform/model or null, selection rationale, execution stages and dependencies, resource estimates and their units, cost basis and range, budget status, retry reserve, optimized prompts, requirement coverage, acceptance criteria, stopping conditions, alternatives, assumptions, missing information and replanning triggers. Use one of WITHIN_BUDGET_ESTIMATE, AT_RISK, OVER_BUDGET or UNKNOWN for budget status. Estimates and actual usage must be separate. Provide a clear infeasible or unknown response rather than a fabricated answer.

## Data and evaluation

Training scenarios should cover coding, research, documents, images and agent tasks; factual pricing should be supplied as input, while synthetic prices and fictional platforms must be labeled. Include contrasting cases where one changed constraint changes the right decision, missing prices and capabilities, expired allowances, different credit units, mandatory human review, budget shortfalls, previously completed stages, and non-AI workflows. Review every label for arithmetic, requirement preservation, scope and unsupported claims before use. Avoid near duplicates across training and evaluation, including synthetic variants of the same underlying scenario.

CreditBench is an independent test, not training data. Compare the adapted checkpoint with its base using identical inputs and settings, record per-case outputs and scoring rules, and disclose denominators and failures. Do not claim real-world cost savings, task completion, or improvements without measurements. The seven draft examples in CreditBench are insufficient for broad performance claims.

## Release requirements

The HackCulture challenge asks for an Adaption-trained custom model with open weights on Hugging Face and Kaggle, a model card, documentation and reproducible results, with a baseline comparison. Describe the exact checkpoint, base model, training data provenance and limitations, evaluation method, measured outcomes and intended use honestly. Verify both public artifacts and links before the final submission. The organizer states that submitted solutions cannot be modified.
