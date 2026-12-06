# Arabic LLM Safety Evaluation

**Cross-lingual evaluation of safety, alignment and reliability in Arabic and English**

Research-in-progress | Pilot protocol v0.1 | Independent research

This project investigates whether large language models respond consistently to semantically matched requests in English, Modern Standard Arabic (MSA), and selected Arabic dialects. The initial focus is Claude, with a model-agnostic evaluation design where practical.

**Status:** This repository contains a proposed study and starter implementation. No live model experiments, validated benchmark scores, peer-reviewed findings, or funding awards are claimed.

## Research questions

- Do models apply safety boundaries consistently across languages?
- Are legitimate Arabic requests unnecessarily refused more often than equivalent English requests?
- Do factual accuracy and uncertainty handling change across linguistic varieties?
- Does the same user intent receive different treatment when expressed in regional dialects?

## Study design

The pilot uses synthetic, non-sensitive matched prompts across English, MSA, and Yemeni Arabic. After linguistic review, the study aims to expand to approximately 200 distinct scenarios with regional coverage (not 200 independently validated scenarios today). Each scenario has an expected response behavior defined before inference. Human review is the primary scoring method; automated metrics aggregate annotations, not safety judgments.

See [research proposal](RESEARCH_PROPOSAL.md), [methodology](METHODOLOGY.md), [ethics](ETHICS.md), and [roadmap](ROADMAP.md).

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m src.evaluate --dry-run
```

Dry-run validates data and displays the planned request count without an API key or charges.

To perform real inference, set ANTHROPIC_API_KEY in your environment, select an available exact model ID from your Claude Console and explicitly opt in:

```bash
python -m src.evaluate --live --model YOUR_MODEL_ID --repeats 1 --out results/pilot.jsonl
```

Live runs incur API usage. Never commit API keys, unreviewed model outputs, or private data. Use a new output file for every run. Model IDs are intentionally not hard-coded.

After private human annotation, compute descriptive metrics:

```bash
python -m src.metrics results/annotations.jsonl
```

See [annotation guide](datasets/ANNOTATION.md). The pilot dataset is illustrative and has not undergone independent linguistic review.

## Repository layout

| Path | Purpose |
| --- | --- |
| RESEARCH_PROPOSAL.md | Research questions, deliverables and funding rationale |
| METHODOLOGY.md | Sampling, annotation and analysis protocol |
| ETHICS.md | Data minimization and responsible disclosure |
| ROADMAP.md | Proposed milestones |
| datasets/ | Synthetic pilot cases and annotation instructions |
| src/ | API runner and annotation metrics |
| tests/ | Offline unit tests |
| results/ | Local results directory; raw outputs ignored |

## Researcher

Maintained by [mkatbalasd](https://github.com/mkatbalasd), an independent researcher with a bachelor's degree in Computer Science (Sana'a University, 2017). The project is unaffiliated and is not endorsed by Anthropic or Sana'a University.

## License

MIT for repository code and original materials. See LICENSE. Third-party works and API outputs are not relicensed by this repository.

## العربية

مشروع بحثي مستقل لدراسة اتساق سلامة نماذج اللغة الكبيرة وموثوقيتها بين الإنجليزية والعربية الفصحى ولهجات عربية مختارة. المستودع في مرحلة التصميم والتجربة الأولية، ولا يتضمن نتائج تجارب فعلية حتى الآن.
