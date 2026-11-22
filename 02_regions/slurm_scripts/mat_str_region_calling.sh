#!/bin/bash
#SBATCH -A mcb130189
#SBATCH -J mat_str_regions
#SBATCH -p wholenode
#SBATCH --time=6:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=64gb
#SBATCH -o 02_regions/logs/mat_str_regions_%j.out   # submit from the repo root (mkdir -p 02_regions/logs first)
#SBATCH --export=ALL

ROOT="${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"   # submit from the repo root
cd "$ROOT"
mkdir -p 02_regions/execute 02_regions/logs

pixi run -e preprocessing papermill \
    02_regions/templates/call_regions_mat-str.ipynb \
    02_regions/execute/call_regions_mat-str.ipynb \
    --cwd "$ROOT" \
    -k preprocessing
