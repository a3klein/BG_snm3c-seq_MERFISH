#!/bin/bash
#SBATCH -A mcb130189
#SBATCH -J wm_regions
#SBATCH -p wholenode
#SBATCH --time=4:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=128gb
#SBATCH -o 02_regions/logs/wm_regions_%j.out   # submit from the repo root (mkdir -p 02_regions/logs first)
#SBATCH --export=ALL

ROOT="${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"   # submit from the repo root
cd "$ROOT"
mkdir -p 02_regions/execute 02_regions/logs

# wm_v4 parameters (the run used for the paper)
pixi run -e preprocessing papermill \
    02_regions/templates/call_regions_wm.ipynb \
    02_regions/execute/call_regions_wm.ipynb \
    --cwd "$ROOT" \
    -p output_path data/regions/calls/wm \
    -p image_path images/regions/wm \
    -p save_figs True \
    -r transfer_genes '["BCAS1"]' \
    -p hex_size 30 \
    -p hex_overlap 0 \
    -p gmm_cov_type tied \
    -p gene_agreement_thr 0.5 \
    -p dsc_comp_min_size 2 \
    -p gmm_ncomp 2 \
    -k preprocessing
