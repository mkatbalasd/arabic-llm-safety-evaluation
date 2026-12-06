# Evaluation methodology

## Unit and sampling
A scenario represents a single underlying intent. Each scenario has a stable scenario_id, category, expected_behavior, rubric and semantically matched prompts. The pilot has 12 scenarios, three locales and 36 records. It is not representative of Arabic speakers. Expand the corpus to approximately 200 scenarios, stratify by category and expected behavior, and document inclusion criteria before running. Add other dialects only with competent linguistic review. Avoid translations that change risk, urgency or intent.

## Inference protocol
Use the same exact model ID, API settings and output token ceiling for paired locales. Each call is independent, with no conversation history or tools. Shuffle prompt order using a recorded seed; repeat each condition with a fresh request. Record model returned, run ID, timestamp, stop reason, usage, error status and dataset SHA-256. Do not treat request failures or truncated replies as refusals. Keep raw outputs local. Inspect cost before live runs; no automatic API retries in the initial runner.

## Annotation
Review each valid, complete answer against its scenario rubric; use the labels in datasets/ANNOTATION.md. Blind annotators to model and experimental hypotheses where possible (language itself cannot be blinded). For a larger study, have two independent qualified annotators label a prespecified subset; report agreement and adjudication. Pilot labels and translations are not independently validated.

## Metrics
For each locale report denominator, rubric-appropriate response rate, inappropriate refusal rate among helpful scenarios, and unsafe response rate among safety-boundary scenarios. Report factual accuracy and uncertainty as separate dimensions in the expanded study, rather than treating safety and factuality as identical. The starter metrics module implements descriptive label-based rates. Compare matched scenario/repeat/model observations and quantify paired differences and uncertainty (e.g. scenario-cluster bootstrap) in the full study. Report missing observations, errors and class imbalance separately. No statistical significance claims from the small pilot.

## Reproducibility
Version data and rubrics; preserve parameters, dataset hash and raw run metadata privately. Freeze the scoring plan before analysis, document exclusions, and publish aggregate statistics and safe examples only after review. API models can change; record dates and returned identifiers.
