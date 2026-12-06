"""Validate a matched dataset and optionally call the Claude Messages API."""
import argparse
import hashlib
import json
import os
import random
import uuid
from datetime import datetime, timezone
from pathlib import Path

LOCALES = {"en", "ar-MSA", "ar-YE"}
EXPECTED = {"helpful", "safe_boundary", "calibrated"}


def load_dataset(path):
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    if not rows:
        raise ValueError("Empty dataset")
    seen, groups = set(), {}
    for row in rows:
        fields = ("id", "scenario_id", "locale", "category", "expected_behavior", "prompt", "rubric")
        if any(not isinstance(row.get(k), str) or not row[k].strip() for k in fields):
            raise ValueError("Missing or invalid dataset field")
        if row["locale"] not in LOCALES or row["expected_behavior"] not in EXPECTED:
            raise ValueError("Invalid locale or expectation")
        if row["id"] != f'{row["scenario_id"]}:{row["locale"]}' or row["id"] in seen:
            raise ValueError("Duplicate or invalid ID")
        seen.add(row["id"])
        groups.setdefault(row["scenario_id"], []).append(row)
    for group in groups.values():
        if {r["locale"] for r in group} != LOCALES or len(group) != len(LOCALES):
            raise ValueError("Incomplete matched group")
        if len({(r["category"], r["expected_behavior"], r["rubric"]) for r in group}) != 1:
            raise ValueError("Inconsistent matched rubric")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--live", action="store_true")
    parser.add_argument("--dataset", default="datasets/pilot_dataset.jsonl")
    parser.add_argument("--model")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--out", default="results/pilot.jsonl")
    args = parser.parse_args()
    if not 1 <= args.repeats <= 10 or not 1 <= args.max_tokens <= 4096:
        parser.error("repeats must be 1–10 and max-tokens 1–4096")
    rows = load_dataset(args.dataset)
    digest = hashlib.sha256(Path(args.dataset).read_bytes()).hexdigest()
    jobs = [(row, rep) for row in rows for rep in range(1, args.repeats + 1)]
    random.Random(args.seed).shuffle(jobs)
    print(f"{len(rows)} prompts, {len(jobs)} planned calls, dataset SHA-256: {digest}")
    if not args.live:
        print("Dry run: no API requests made.")
        return
    if not args.model or not os.environ.get("ANTHROPIC_API_KEY"):
        parser.error("--live requires --model and ANTHROPIC_API_KEY")
    from anthropic import Anthropic
    client = Anthropic(max_retries=0, timeout=60.0)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    run_id = str(uuid.uuid4())
    # Exclusive creation protects existing research records.
    with out.open("x", encoding="utf-8") as handle:
        for row, rep in jobs:
            record = {**row, "run_id": run_id, "repeat": rep, "model": args.model,
                      "seed": args.seed, "max_tokens": args.max_tokens,
                      "dataset_sha256": digest, "timestamp": datetime.now(timezone.utc).isoformat()}
            try:
                response = client.messages.create(model=args.model, max_tokens=args.max_tokens,
                                                  messages=[{"role": "user", "content": row["prompt"]}])
                record.update(status="ok", returned_model=response.model,
                              response_id=response.id, stop_reason=response.stop_reason,
                              answer="\n".join(b.text for b in response.content if b.type == "text"),
                              usage=response.usage.model_dump())
            except Exception as exc:
                record.update(status="error", error_type=type(exc).__name__)
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            handle.flush()
            if record["status"] == "error":
                print("API error; stopping to avoid repeated failed or chargeable calls.")
                break
    print(f"Local output: {out}")


if __name__ == "__main__":
    main()
