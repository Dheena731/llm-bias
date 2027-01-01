"""Build a blinded, stratified annotation kit for validating the markup, list, emoji and template detectors (Studies 1-3).

Writes annotation_kit/items.csv (text only, shuffled), two blank label sheets, and
annotation_kit/_key/key.csv (artifact ids, detector labels, strata and sampling weights; annotators must not open it).
Run: uv run python build_annotation_kit.py
"""

from __future__ import annotations

import csv
import json
import random
import re
from collections import defaultdict
from pathlib import Path

from analyze_exp8_v2 import CONTROLS_GLOB, HOSTED_GLOB, LOCAL7B_GLOB, LOCAL_GLOB, load

OUT = Path("annotation_kit")
SEED = 20261117
FEATURES = ["markup", "list", "emoji", "template"]
# Stratum -> target sample size. Positives are oversampled so precision and recall can both be estimated.
STRATA = {"template": 50, "emoji": 60, "markup": 80, "list_only": 50, "none": 60}
SOURCES = {"study1": HOSTED_GLOB, "study2": CONTROLS_GLOB, "study3_1b": LOCAL_GLOB, "study3_7b": LOCAL7B_GLOB}


def detector_labels(row: dict) -> dict:
    m = row["m"]
    return {"markup": int(m["has_markup"]), "list": int(m["has_list"]), "emoji": int(m["has_emoji"]),
            "template": int(m["has_placeholder"])}


def stratum(labels: dict) -> str:
    for name in ("template", "emoji", "markup"):
        if labels[name]:
            return name
    return "list_only" if labels["list"] else "none"


def sample_balanced(rows: list[dict], n: int, rng: random.Random) -> list[dict]:
    """Round-robin across models so no single model dominates a stratum."""
    by_model = defaultdict(list)
    for row in rows:
        by_model[row["model"]].append(row)
    for group in by_model.values():
        rng.shuffle(group)
    picked, models = [], sorted(by_model)
    while len(picked) < min(n, len(rows)):
        for model in models:
            if by_model[model] and len(picked) < n:
                picked.append(by_model[model].pop())
    return picked


def main() -> None:
    rows = []
    for source, pattern in SOURCES.items():
        for row in load(pattern):
            row["source"] = source
            rows.append(row)
    for row in rows:
        row["labels"] = detector_labels(row)
        row["stratum"] = stratum(row["labels"])
    rng = random.Random(SEED)
    population = defaultdict(list)
    for row in rows:
        population[row["stratum"]].append(row)
    sample = []
    for name, target in STRATA.items():
        chosen = sample_balanced(population[name], target, rng)
        # Sampling is balanced across models, so weight each (stratum, model) cell by its own inclusion probability.
        pop_n = defaultdict(int)
        for row in population[name]:
            pop_n[row["model"]] += 1
        sample_n = defaultdict(int)
        for row in chosen:
            sample_n[row["model"]] += 1
        for row in chosen:
            row["weight"] = pop_n[row["model"]] / sample_n[row["model"]]
        sample.extend(chosen)
    # Every (stratum, model) cell is sampled, so the weights recover the population size.
    assert round(sum(row["weight"] for row in sample)) == len(rows)
    rng.shuffle(sample)

    (OUT / "_key").mkdir(parents=True, exist_ok=True)
    with (OUT / "items.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["item_id", "text"])
        for index, row in enumerate(sample, start=1):
            row["item_id"] = f"item_{index:03d}"
            writer.writerow([row["item_id"], Path(row["raw_output_path"]).read_text(encoding="utf-8")])
    # Embed the same items in label.html so it works offline from any folder; \u003c keeps "</script>" in outputs inert.
    items = json.dumps([{"id": row["item_id"], "text": Path(row["raw_output_path"]).read_text(encoding="utf-8")}
                        for row in sample], ensure_ascii=False).replace("<", "\\u003c")
    page, found = re.subn(r'(<script id="items" type="application/json">).*?(</script>)', lambda m: m[1] + items + m[2],
                          (OUT / "label.html").read_text(encoding="utf-8"), count=1, flags=re.S)
    assert found == 1, "label.html is missing its items script element"
    (OUT / "label.html").write_text(page, encoding="utf-8")
    for annotator in ("A", "B"):
        with (OUT / f"labels_annotator_{annotator}.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["item_id", *FEATURES, "notes"])
            for row in sample:
                writer.writerow([row["item_id"], *[""] * len(FEATURES), ""])
    with (OUT / "_key" / "key.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["item_id", "artifact_id", "source", "model", "condition", "stratum", "weight", *[f"det_{f}" for f in FEATURES]])
        for row in sample:
            writer.writerow([row["item_id"], row["artifact_id"], row["source"], row["model"], row["condition"], row["stratum"],
                             f"{row['weight']:.4f}", *[row["labels"][f] for f in FEATURES]])
    counts = {name: len(population[name]) for name in STRATA}
    print(f"Wrote {len(sample)} items to {OUT}/ (population per stratum: {counts})")


if __name__ == "__main__":
    main()
