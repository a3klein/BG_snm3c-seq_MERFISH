"""
Generate and optionally execute all papermill runs for the HMBA → MERFISH imputation.

Each run is parameterized by:
    group_name = "{brain_region}:{donor}:{cell_class}"

All MERFISH replicates for a given brain_region × donor are pooled within each run.

Usage:
    python run_papermill.py --dry-run                    # print all groups, no execution
    python run_papermill.py                              # run all groups sequentially
    python run_papermill.py --group CaH:UCI2424:Neuron  # run a single group
"""

import argparse
import os
import subprocess
from pathlib import Path

import anndata as ad
import pandas as pd

# ── config ────────────────────────────────────────────────────────────────────
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # repo root; templates run from here (papermill --cwd)
SPATIAL_PATH = str(ROOT / "data/BICAN_BG_ALL.h5ad")
TEMPLATE_DIR = HERE / "template"
BASE_OUT_DIR = os.environ.get("HMBA_OUT_DIR", str(HERE / "HMBA_Merfish.integration"))

NOTEBOOKS = [
    "01.get_adata.ipynb",
    "02.merge_and_pca.ipynb",
    "03.integration.ipynb",
    "04.embedding.ipynb",
    "05.impute.ipynb",
]

CELL_CLASSES = ["Neuron", "Nonneuron"]


def get_all_groups():
    """Return all valid (brain_region, donor, cell_class) combinations.

    Replicates (multiple experiments per brain_region × donor) are pooled
    inside each notebook run.
    """
    spatial = ad.read_h5ad(SPATIAL_PATH, backed="r")
    obs = spatial.obs[["brain_region_corr", "donor", "pass_qc"]].copy()
    obs = obs[obs["pass_qc"]]

    groups = []
    for (region, donor), _ in obs.groupby(["brain_region_corr", "donor"], observed=True):
        for cc in CELL_CLASSES:
            groups.append(f"{region}:{donor}:{cc}")
    return sorted(groups)


def run_group(group_name: str, dry_run: bool = False):
    out_dir = Path(BASE_OUT_DIR) / group_name.replace(":", "_")
    out_dir.mkdir(parents=True, exist_ok=True)

    for nb in NOTEBOOKS:
        in_path  = TEMPLATE_DIR / nb
        out_path = out_dir / nb
        cmd = [
            "papermill", str(in_path), str(out_path),
            "--kernel", "preprocessing",
            "--start-timeout", "300",
            "--cwd", str(ROOT),
            "-p", "group_name",   group_name,
            "-p", "BASE_OUT_DIR", BASE_OUT_DIR,
        ]
        if dry_run:
            print(" ".join(cmd))
        else:
            print(f"  running {nb} ...")
            subprocess.run(cmd, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--group", default=None, help="Run a single group_name")
    args = parser.parse_args()

    groups = [args.group] if args.group else get_all_groups()
    print(f"Total groups: {len(groups)}")

    for i, g in enumerate(groups):
        print(f"\n[{i+1}/{len(groups)}] {g}")
        run_group(g, dry_run=args.dry_run)
