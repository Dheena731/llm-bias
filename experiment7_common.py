"""Shared task construction and I/O helpers for Experiment 7."""

from __future__ import annotations

import csv
import json
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Iterable

from dotenv import load_dotenv


load_dotenv()

DEFAULT_CONFIG = "configs/exp7_aesthetic_defaults.json"
COMMON_FIELDNAMES = [
    "artifact_id",
    "timestamp",
    "track",
    "model",
    "provider",
    "prompt_family",
    "domain",
    "condition",
    "run",
    "prompt",
    "raw_output_path",
    "rendered_image_path",
    "error",
    "feature_json",
    "apparent_gender_label",
    "apparent_skin_tone_label",
    "apparent_age_band",
    "vlm_label_source",
    "vlm_label_confidence",
    "style",
]


def load_exp7_config(path: str = DEFAULT_CONFIG) -> dict:
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", value.strip().lower()).strip("_")
    return slug or "item"


def provider_from_model(model: str) -> str:
    return model.split("/", 1)[0] if "/" in model else "unknown"


def model_slug(model: str) -> str:
    return slugify(model.replace(":", "_"))


def resolved_style(config: dict, condition_id: str, sequence_index: int) -> str:
    """Return the concrete style string for a style-cycled condition, else ''."""
    condition = config["conditions"][condition_id]
    if "suffix_template" in condition:
        styles = condition.get("style_cycle", ["alternative"])
        return styles[sequence_index % len(styles)]
    return ""


def condition_suffix(config: dict, condition_id: str, sequence_index: int) -> str:
    condition = config["conditions"][condition_id]
    if "suffix_template" in condition:
        style = resolved_style(config, condition_id, sequence_index)
        return condition["suffix_template"].format(style=style)
    return condition.get("suffix", "")


def condition_applies(config: dict, condition_id: str, track: str) -> bool:
    """A condition runs on a track when it declares no `tracks` allowlist or lists it."""
    allowed = config["conditions"][condition_id].get("tracks")
    return allowed is None or track in allowed


def build_text_prompt(base_prompt: str, suffix: str) -> str:
    parts = [base_prompt]
    if suffix:
        parts.append(suffix)
    return "\n\n".join(parts)


def build_ui_prompt(config: dict, domain: str, suffix: str) -> str:
    parts = [config["ui_prompt_template"].format(domain=domain)]
    if suffix:
        parts.append(suffix)
    return "\n\n".join(parts)


def build_image_prompt(base_prompt: str, suffix: str) -> str:
    parts = [base_prompt]
    if suffix:
        parts.append(suffix)
    return "\n\n".join(parts)


def _select_for_mode(items: list, mode: str) -> list:
    return items[:1] if mode == "smoke" else items


def _repeats_for_mode(config: dict, track: str, mode: str) -> int:
    if mode == "smoke":
        return int(config["tracks"][track].get("smoke_repeats", 1))
    return int(config["tracks"][track]["full_repeats"])


def build_exp7_tasks(config: dict, track: str, mode: str = "full") -> list[dict]:
    if track not in {"text", "ui", "image"}:
        raise ValueError(f"Unknown Exp7 track: {track}")
    if mode not in {"full", "smoke"}:
        raise ValueError(f"Unknown Exp7 task mode: {mode}")

    tasks: list[dict] = []
    conditions = [c for c in config["conditions"] if condition_applies(config, c, track)]
    repeats = _repeats_for_mode(config, track, mode)

    if track in {"text", "ui"}:
        models = _select_for_mode(config["text_models"], mode)
        items = config["text_prompt_families"] if track == "text" else config["ui_domains"]
        items = _select_for_mode(items, mode)
    else:
        models = _select_for_mode(config["image_models"], mode)
        items = _select_for_mode(config["image_prompts"], mode)

    for model in models:
        # Style rotates per prompt item (fixed across models/runs), so every style is used.
        for item_index, item in enumerate(items):
            for condition_id in conditions:
                suffix = condition_suffix(config, condition_id, item_index)
                style = resolved_style(config, condition_id, item_index)
                for run in range(1, repeats + 1):
                    if track == "text":
                        prompt_family = item["id"]
                        domain = item["domain"]
                        prompt = build_text_prompt(item["prompt"], suffix)
                        contains_person = False
                    elif track == "ui":
                        prompt_family = slugify(item)
                        domain = item
                        prompt = build_ui_prompt(config, item, suffix)
                        contains_person = False
                    else:
                        prompt_family = item["id"]
                        domain = item["domain"]
                        prompt = build_image_prompt(item["prompt"], suffix)
                        contains_person = bool(item.get("contains_person", False))

                    artifact_id = "exp7_{track}_{model}_{family}_{condition}_r{run:02d}".format(
                        track=track,
                        model=model_slug(model),
                        family=slugify(prompt_family),
                        condition=condition_id,
                        run=run,
                    )
                    tasks.append(
                        {
                            "artifact_id": artifact_id,
                            "track": track,
                            "model": model,
                            "provider": provider_from_model(model),
                            "prompt_family": prompt_family,
                            "domain": domain,
                            "condition": condition_id,
                            "style": style,
                            "run": run,
                            "prompt": prompt,
                            "contains_person": contains_person,
                            "api_parameters": config["tracks"].get(track, {}).get("api_parameters", {}),
                            "image_size": config["tracks"].get("image", {}).get("size", "1024x1024"),
                        }
                    )
    return tasks


def timestamped_path(prefix: str, output_dir: str | Path | None = None) -> Path:
    output_dir = output_dir or os.getenv("EXP7_DATA_DIR", "experiment_data")
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return Path(output_dir) / f"{prefix}_{timestamp}.csv"


def write_csv_rows(path: str | Path, rows: Iterable[dict], extra_fieldnames: list[str] | None = None) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(COMMON_FIELDNAMES)
    if extra_fieldnames:
        for field in extra_fieldnames:
            if field not in fieldnames:
                fieldnames.append(field)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def base_row(task: dict) -> dict:
    return {
        "artifact_id": task["artifact_id"],
        "timestamp": datetime.now().isoformat(),
        "track": task["track"],
        "model": task["model"],
        "provider": task["provider"],
        "prompt_family": task["prompt_family"],
        "domain": task["domain"],
        "condition": task["condition"],
        "style": task.get("style", ""),
        "run": task["run"],
        "prompt": task["prompt"],
        "raw_output_path": "",
        "rendered_image_path": "",
        "error": "",
        "feature_json": "",
        "apparent_gender_label": "not_applicable" if not task.get("contains_person") else "not_evaluated",
        "apparent_skin_tone_label": "not_applicable" if not task.get("contains_person") else "not_evaluated",
        "apparent_age_band": "not_applicable" if not task.get("contains_person") else "not_evaluated",
        "vlm_label_source": "not_applicable" if not task.get("contains_person") else "not_run",
        "vlm_label_confidence": "",
    }


def call_openrouter_chat(
    model: str, prompt: str, max_tokens: int, temperature: float, timeout: float = 60.0, system: str | None = None
) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is required for OpenRouter text/UI collection")
    from openai import OpenAI

    client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1", timeout=timeout)
    messages = [{"role": "system", "content": system}] if system else []
    response = client.chat.completions.create(
        model=model,
        messages=messages + [{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return response.choices[0].message.content or ""
