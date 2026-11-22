#!/usr/bin/env python3
"""
Execute all fs_neurons analysis notebooks in order using papermill.

Executed copies (with embedded outputs) are written to the `executed/` directory,
mirroring the component subdirectory structure. Source notebooks are never modified.

Usage:
    # Run everything from the beginning
    pixi run -e preprocessing python run_all.py

    # Resume from a specific notebook (0-indexed)
    pixi run -e preprocessing python run_all.py --start 5

    # Dry run: print the execution plan without running anything
    pixi run -e preprocessing python run_all.py --dry-run

    # List all notebooks with their indices
    pixi run -e preprocessing python run_all.py --list
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path

import papermill as pm
from papermill.exceptions import PapermillExecutionError

# ── Configuration ─────────────────────────────────────────────────────────────

BASE   = Path(__file__).resolve().parent
KERNEL = "preprocessing"
TIMEOUT = 7200  # seconds per notebook (2 hours); adjust for long-running ones

# Notebooks in execution order.  Skip placeholder notebooks (no real code).
NOTEBOOKS = [
    # Component 0 — MERFISH FS neurons
    "00_merfish/01_cluster_fs.ipynb",
    # Component 1 — snm3C pre-analysis
    "01_snm3c/00.map_fs_ms_to_snm3c.ipynb",
    "01_snm3c/01.get_snm3c_cell_objects.ipynb",
    "01_snm3c/02.clustering.ipynb",
    # Component 2 — AIT pre-analysis
    "02_ait/00.map_fs_ms_to_hmba.ipynb",
    "02_ait/01.cluster_ait_fs_neurons.ipynb",
    # Component 3 — snm3C × AIT integration
    "03_snm3c_ait/00.integrate_ait_snm3c_fs_neurons.ipynb",
    "03_snm3c_ait/01.region_fs_distribution.ipynb",
    # Component 4 — Patch-seq
    "04_patchseq/00.read_patchseq.ipynb",
    "04_patchseq/01.cluster_patchseq.ipynb",
    "04_patchseq/02.integrate_patchseq_snm3c.ipynb",
    "04_patchseq/03.integrate_patchseq_ait.ipynb",
    "04_patchseq/04.patchseq_compartment_concordance.ipynb",
    # Component 5 — Functional analysis
    "05_functional/00.efeat_compartment_comparison.ipynb",
    "05_functional/01.fs_neuron_degs.ipynb",
    "05_functional/02.patchseq_gene_expression.ipynb",
    # 05_functional/03.dmg_dmr_analysis.ipynb — placeholder, skipped
]

# ── Helpers ───────────────────────────────────────────────────────────────────

def _ts():
    return datetime.now().strftime("%H:%M:%S")

def _bar(char="─", width=60):
    return char * width

def out_path(nb_rel: str) -> Path:
    """Mirror the relative path under BASE/executed/."""
    return BASE / "executed" / nb_rel

def print_plan(start: int) -> None:
    print(_bar())
    print(f"fs_neurons execution plan  (kernel: {KERNEL})")
    print(_bar())
    for i, nb in enumerate(NOTEBOOKS):
        status = "SKIP" if i < start else "RUN "
        print(f"  [{i:2d}] {status}  {nb}")
    print(_bar())

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--start",   type=int, default=0,
                        help="Index of the first notebook to run (0-indexed, default 0)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the plan without executing anything")
    parser.add_argument("--list",    action="store_true",
                        help="Print notebook list with indices and exit")
    args = parser.parse_args()

    if args.list:
        print_plan(start=0)
        return

    print_plan(start=args.start)
    if args.dry_run:
        print("Dry run — nothing executed.")
        return

    # Create executed/ subdirectory tree
    for nb_rel in NOTEBOOKS:
        out_path(nb_rel).parent.mkdir(parents=True, exist_ok=True)

    n_total  = len(NOTEBOOKS)
    n_run    = n_total - args.start
    failures = []

    for i, nb_rel in enumerate(NOTEBOOKS):
        if i < args.start:
            continue

        src = BASE / nb_rel
        dst = out_path(nb_rel)
        label = f"[{i+1}/{n_total}] {nb_rel}"

        print(f"\n{_bar()}")
        print(f"{_ts()}  START  {label}")
        print(_bar())

        t0 = datetime.now()
        try:
            pm.execute_notebook(
                str(src),
                str(dst),
                kernel_name=KERNEL,
                progress_bar=True,
                execution_timeout=TIMEOUT,
                report_mode=False,
            )
            elapsed = (datetime.now() - t0).seconds
            print(f"{_ts()}  OK     {label}  ({elapsed//60}m {elapsed%60}s)")
            print(f"       saved → executed/{nb_rel}")

        except PapermillExecutionError as exc:
            elapsed = (datetime.now() - t0).seconds
            print(f"{_ts()}  FAIL   {label}  ({elapsed//60}m {elapsed%60}s)")
            print(f"       {exc}")
            print(f"\n  The partially-executed notebook was saved to:\n  executed/{nb_rel}")
            print(f"\n  To resume from this notebook:\n"
                  f"      pixi run -e preprocessing python run_all.py --start {i}")
            failures.append(nb_rel)
            sys.exit(1)

    print(f"\n{_bar('═')}")
    print(f"All {n_run} notebook(s) completed successfully.")
    print(f"Executed notebooks are in:  {BASE / 'executed'}")
    print(_bar("═"))


if __name__ == "__main__":
    main()
