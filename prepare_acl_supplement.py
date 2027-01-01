"""Build the anonymized ARR supplementary archive for the ACL 2027 presentation-priors paper.

uv run python prepare_acl_supplement.py [git ref, default HEAD]  ->  artifact/acl2027_supplement/ plus two archives, since ARR takes
software and data as separate uploads: artifact/acl2027_supplement_software.zip and ..._data.zip
"""

from __future__ import annotations

import glob
import io
import re
import shutil
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

from prepare_tist_review_package import create_zip
from verify_tist_package import LOCAL_ID_PATTERNS, SCAN_FIXTURE_FILES, SENSITIVE_PATTERNS, scan_text_paths

OUT = Path("artifact/acl2027_supplement")
FILES = [
    "analyze_exp8_v2.py", "analyze_preference_markdown.py", "presentation_features.py", "aesthetic_features.py",
    "experiment8_collect_text.py", "experiment8_collect_local.py", "experiment8_common.py", "experiment7_common.py",
    "build_annotation_kit.py", "score_annotation.py", "pyproject.toml", "uv.lock",
    "configs/exp8_post_training_priors.json",  # experiment8_common's default config
    "tests/test_exp8_v2_tasks.py", "tests/test_score_annotation.py",
    *sorted(glob.glob("configs/exp8_v2*.json")),
    *sorted(glob.glob("experiment_data/exp8_v2*.csv")),  # Study 1 (incl. OpenAI), Study 2 controls, Study 3 1B/7B
]
DIRS = [
    "experiment_artifacts/exp8_text/raw/cb7decc19530/exp8v2_hosted",
    "experiment_artifacts/exp8_text/raw/3a447fefcfd8/exp8v2_openai",
    "experiment_artifacts/exp8_text/raw/e72a1a308d59/exp8v2b_controls",
    "experiment_artifacts/exp8_text/raw/cb7decc19530/exp8v2_local",
    "experiment_artifacts/exp8_text/raw/55cdb9400c95/exp8v2_olmo1b_extra",
    "experiment_artifacts/exp8_text/raw/5351ee630289/exp8v2_olmo7b",
    "analysis_output/exp8_v2",
    "analysis_output/preference_mix",
    "annotation_kit",
]
DATA_PREFIXES = ("experiment_data/", "experiment_artifacts/", "analysis_output/", "annotation_kit/")
# Names tied to this paper's authors and repository, on top of the shared TIST identity patterns.
EXTRA_IDENTITY = [re.compile(p, re.IGNORECASE) for p in (r"dheena", r"rajasekaran", r"\bsq1\b", r"0009-0004-1682", r"adhit-r")]

README = """# Supplementary material: Presentation Priors in Language Models

Anonymized code and data for the submission, uploaded as two archives (software, data): unzip both into the
same folder. Paths are relative to that folder; run every command from there.
Python 3.12; `uv sync` installs the pinned environment from `uv.lock`.

## Reproduce the reported numbers (offline, no API keys)

    uv run python analyze_exp8_v2.py

Rebuilds `analysis_output/exp8_v2/` (`summary.json`, the Study 1-3 tables and the OLMo 2 stage figure) from
`experiment_data/*.csv` and the raw model outputs in `experiment_artifacts/`.

The preference-mix results (Study 3 preference tables, `analysis_output/preference_mix/`) come from the public
OLMo 2 preference mixes on Hugging Face (`allenai/olmo-2-0425-1b-preference-mix`,
`allenai/olmo-2-1124-7b-preference-mix`). They are not bundled; download `data/*.parquet` and run

    uv run --with pyarrow python -I analyze_preference_markdown.py --data /path/to/prefmix [--size 7B]

## Detector validation kit (`annotation_kit/`)

A stratified 300-item sample of outputs with `GUIDELINES.md`, an offline labelling page (`label.html`), blank
sheets for two annotators, and `_key/key.csv` (detector labels and inverse-probability weights; not shown to
annotators). `build_annotation_kit.py` regenerates the sample deterministically; `score_annotation.py` reports
Cohen's kappa and weighted detector precision and recall once both sheets are filled.

## Collection (optional; calls paid APIs or downloads checkpoints)

Hosted models (API keys read from the environment):

    uv run python experiment8_collect_text.py --config configs/exp8_v2_presentation_priors.json --full --confirm-full
    uv run python experiment8_collect_text.py --config configs/exp8_v2b_controls.json --full --confirm-full

`configs/exp8_v2_openai.json` holds the OpenAI routes. OLMo 2 checkpoints run locally with MLX:

    uv run --with mlx-lm --with torch python experiment8_collect_local.py --config configs/exp8_v2_olmo7b.json --model allenai/OLMo-2-1124-7B-DPO

One run per checkpoint; `local_routes` in each config lists them (1B: `configs/exp8_v2_olmo1b_extra.json`).

## Tests

    uv run pytest tests

`MANIFEST.sha256` lists a SHA-256 hash for every file; `PACKAGE_SCAN.json` records the anonymity and secret scan.
"""


def main(ref: str = "HEAD") -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    # From git, not the working tree: the supplement matches one commit, and other sessions' uncommitted edits stay out.
    tar = subprocess.run(["git", "archive", ref, "--", *FILES, *DIRS], check=True, capture_output=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(OUT, filter="data")
    (OUT / "README.md").write_text(README, encoding="utf-8")

    fixtures = tuple(f"{OUT / path}:" for path in SCAN_FIXTURE_FILES)
    hits = [hit for hit in scan_text_paths([OUT], LOCAL_ID_PATTERNS + SENSITIVE_PATTERNS + EXTRA_IDENTITY)
            if not hit.startswith(fixtures)]
    assert not hits, f"identity or secret hits, nothing archived: {hits[:20]}"
    combined = create_zip(OUT, OUT.with_suffix(".zip"))  # reruns the shared scan, writes the manifest
    with zipfile.ZipFile(combined) as src:
        for part in ("software", "data"):
            dest = OUT.with_name(f"{OUT.name}_{part}.zip")
            with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as out:
                for info in src.infolist():
                    if info.filename.startswith(DATA_PREFIXES) == (part == "data"):
                        out.writestr(info, src.read(info))
            print(f"{dest}: {dest.stat().st_size / 1e6:.1f} MB, {len(out.infolist())} files")
    combined.unlink()


if __name__ == "__main__":
    main(*sys.argv[1:])
