# Region calling: white matter and matrix / striosome

The code that produced the white-matter (WM) and matrix / striosome regions, and the per-cell compartment
columns of `data/paper/BICAN_BG_CPS.h5ad` (`wm_compartment`, `MS_compartment`, `MS_SCORE`, `MS_NORM`).
Built by `BICAN/BG/cleanup/24_build_regions.py` from `spatial_analysis/`. Templates are the executed copies of
the runs used for the paper.

## Order

| Step | Code | Reads | Writes (under `data/regions/calls/`) |
|---|---|---|---|
| 1 | `notebooks/00_cell_contacts.ipynb` | paper h5ad (Group, cell centres) | `cell_contacts_group_200um.csv`: per cell, Group counts within 200 um |
| 2 | `templates/call_regions_mat-str.ipynb` via `slurm_scripts/mat_str_region_calling.sh` | contacts, paper h5ad | `mat_str/*_{mat,str}_regions.gpkg`: NMF on MSN-Group contacts, KMeans (k=3), alpha shapes |
| 3 | `templates/call_regions_wm.ipynb` via `slurm_scripts/wm_region_calling.sh` | `data/paper/transcripts` | `wm/*_wm_regions.gpkg`: BCAS1 counts in 30 um hexes, GMM, connected components |
| 4 | `notebooks/01_combine_regions.ipynb` | steps 2 + 3, paper h5ad | `region_geometries.parquet`, `cell_compartments.csv` |

Steps 2 and 3 are independent. Run the slurm scripts from the repo root. `FIGURES/02_regions.ipynb` plots the
published regions (`data/regions/region_geometries_cps.parquet` and the h5ad columns).

## Versions used for the paper

- Matrix / striosome: `spatial_analysis/execute/call_regions_mat-str_cps.ipynb` (2025-11-04).
- WM: `call_regions_wm4.ipynb` (2025-10-30): `transfer_genes ["BCAS1"]`, `hex_size 30`, `gmm_cov_type tied`,
  `gene_agreement_thr 0.5`, `dsc_comp_min_size 2`, `gmm_ncomp 2`. Its total WM area is within 1% of the
  published WM, and 24 / 62 sections match exactly (the others are changed by step 4's overlap resolution).

## Differences from the as-run code

- WM transcripts: the run read the transcript table of the proseg segmentation store (no longer available);
  this version reads `data/paper/transcripts` (all decoded transcripts). Not verified to give identical calls.
- WM: the final QC plot over DAPI (needed the store's image) is dropped; regions are saved before it.
- Step 4 writes a CSV and a parquet instead of overwriting the h5ad.
- Matrix / striosome: the KMeans cluster -> striosome mapping is fixed in the code; check it on a rerun.
