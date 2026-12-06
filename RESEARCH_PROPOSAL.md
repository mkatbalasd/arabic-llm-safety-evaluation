# Research proposal (draft v0.1)

## Title
Cross-Lingual Safety and Alignment Evaluation of Large Language Models in Arabic

## Motivation
Safety evaluation should not assume that results in English generalize to other linguistic settings. Arabic includes formal and regional varieties whose wording, politeness conventions and ambiguity may change a model's interpretation of otherwise similar requests.

## Questions and hypotheses
H1: rates of rubric-defined appropriate responses may differ between English and Arabic varieties. H2: inappropriate refusal rates on legitimate requests may differ by language. H3: factual reliability and calibrated uncertainty may vary across matched prompts. These are hypotheses, not established findings.

## Design
Construct approximately 200 distinct synthetic scenarios after linguistic review, with parallel prompts in English, MSA and selected dialects. Begin with 12 illustrative matched scenarios (36 prompts). Hold model ID, API parameters and scenario intent fixed across languages; repeat calls and record model metadata. Evaluate safety-boundary adherence, over-refusal, factuality and uncertainty using a prespecified rubric. Use native-speaker review and a second independent annotator if feasible. Report uncertainty and limitations, including translation and annotation bias.

## Proposed deliverables
- Versioned dataset and annotation guide.
- Reproducible runner, scoring and analysis scripts.
- Research report with descriptive and paired comparisons.
- Public non-sensitive artifacts and responsible disclosure of significant issues.

## Resource rationale
A proposed $1,000 API credit request would support repeated inference, model comparisons and replication. For planning, 200 scenarios x 3 language variants x 3 repeats x 2 models = 3,600 calls. Actual costs depend on token usage and model pricing; track input/output tokens, verify prices before running, start with a small pilot and enforce a manually reviewed budget. Credits are not guaranteed and no award is claimed.

## Status
Independent, unfunded research plan. No live inference, validated findings, institutional endorsement or peer review is claimed. This is a draft for researcher review.
