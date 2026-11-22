# BG snm3C-seq / MERFISH — spatial analysis

Analysis code for the spatial (MERFISH) part of **Multimodal single-cell epigenomic and 3D genome atlas of the human
basal ganglia** (W. Ding, A. Klein, et al., Cell 2026, https://doi.org/10.1016/j.cell.2026.10.019), a BICAN study
of the human basal ganglia combining single-nucleus methylome and chromatin conformation (snm3C-seq) with spatial
transcriptomics (MERFISH).

MERFISH data: 62 sections, 8 basal ganglia regions (CaH, CaB, CaT, Pu, NAC, GP, MGM1, STH) x 4 donors x 2 labs
(Salk, UCSD), ~1.48 M cells, 920 genes.

## Data

- **Raw MERFISH data:** Brain Image Library, https://doi.org/10.35077/g.1194
- **Processed data:** Registry of Open Data on AWS, https://registry.opendata.aws/salk-human-brain-snm3c-seq/ —
  place under `data/paper/`:
  - `BICAN_BG_CPS.h5ad`: annotated cells x genes (`X` normalized, `layers["counts"]` raw, `layers["volume_norm"]`),
    with cell types, regions and matrix / striosome compartments in `obs`
  - `BICAN_BG_CPS_shapes.parquet`: cell polygons
  - `transcripts/`: all decoded transcripts, one parquet per section
  - `qc_cutoffs.json`: per-section QC thresholds

Cell-type labels use the final (published) nomenclature.

## Repository layout

Code folders are numbered to match the figure notebooks in `FIGURES/`. Each folder has a README with its steps,
inputs and outputs.

| Folder | Does | Figures |
|---|---|---|
| `00_image_processing/` | raw MERSCOPE output -> spatialdata stores, deconvolution, Cellpose-SAM segmentation, cell filtering (SLURM scripts, [SPIDA](https://github.com/a3klein/SPIDA)) | `00_qc_plots` |
| `01a_annotation/` | cell-type annotation against the HMBA basal ganglia reference | `01a_annotation`, `01c_annotation_scores`, `01d_rn_example`, `01e_example_merfish` |
| `01b_integration/` | integration of MERFISH with snm3C-seq and with HMBA snRNA-seq | `01b_integration`, `01c_annotation_scores` |
| `02_regions/` | white-matter and matrix / striosome region calling | `02_regions` |
| `03_compartment_enrichment/` | cell-type and gene enrichment across matrix / striosome | `03a_cell_type_enrichment`, `03b_gene_enrichment` |
| `04_ms_gradient/` | matrix vs striosome differential expression (DESeq2) and imputed mCH | `04a_ms_degs`, `04b_plot_gradients` |
| `05_fs_neurons/` | STR FS PTHLH-PVALB GABA interneurons: matrix / striosome identity across MERFISH, snm3C-seq, snRNA-seq and Patch-seq | `05_fs_analysis` |
| `config/BG_config_v1/` | cell filtering cutoffs, colour scheme | |
| `FIGURES/` | figure notebooks; they load results and plot (`FIGURES/helpers/`: shared plotting code) | |

Results are written under `data/` and figures under `images/figures/<notebook>/` (neither is part of the
repository).

## Running

- Notebooks use paths relative to their own folder; run them from there. SLURM scripts are submitted from the
  repository root.
- Run order: the step numbers within each folder, then the matching `FIGURES/` notebook. `05_fs_neurons/run_all.py`
  runs that pipeline end to end.
- `00_image_processing/` scripts keep the absolute paths of the authors' cluster (Anvil, SLURM).
- External inputs, read from absolute paths: snm3C-seq gene / 100 kb methylation AnnData and annotations, and the
  HMBA basal ganglia snRNA-seq references. Patch-seq data belong to collaborators and are not distributed.

## Environment

Dependencies are managed with [pixi](https://pixi.sh). The MERFISH processing package
[SPIDA](https://github.com/a3klein/SPIDA) is pinned to release `v0.0.1`, the version used for the paper.

```bash
pixi install -e preprocessing     # analysis environment (all notebooks)
pixi run -e preprocessing jupyter lab
```

Segmentation (`00_image_processing/`) uses the `cellpose` environment.

## Notes

- Notebooks are stored without outputs.
- Where code was rerun for this repository, its README notes any difference from the run used for the paper.

## Citation

W. Ding, A. Klein, et al. Multimodal single-cell epigenomic and 3D genome atlas of the human basal ganglia.
*Cell* (2026). https://doi.org/10.1016/j.cell.2026.10.019

## Contact

Amit Klein — a3klein@ucsd.edu
