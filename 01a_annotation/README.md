# Paper annotation (CPS) — the chain that produced `BICAN_BG_CPS.h5ad`

Only the code that produced the paper's cell-type labels (runs of 2025-10-31 .. 2025-11-04). Built by
`BICAN/BG/cleanup/12_build_annotations_paper.py` from the old `annotation/` folder (archived as `BICAN/BG/archive/annotations_pre_paper.tar`); earlier generations (PFV8, proseg,
cellpose_SAM, per-region subclass/neighborhood pipelines) and the Apr 2026 GP revision run are left out.
Paths repointed to the repo layout by `cleanup/15_repoint_annotations_paper.py` (diff in
`cleanup/15_repoint_annotations_paper.diff`); code is otherwise as run.

## Paths

- `run_annotation.ipynb` (run from `01a_annotation/`) fills `{ROOT}` (repo root) and `{REF_DIR}` in the
  slurm scripts. Jobs `cd {ROOT}`, run `pixi run -e preprocessing papermill`, log to `01a_annotation/logs/`.
- Templates run from `{ROOT}`, so their defaults are repo-relative. Notebooks use paths relative to
  `01a_annotation/notebooks/`. The combine writes `data/annotation/BICAN_BG_CPS.h5ad`, not `data/paper/`.
- Executed records: `execute/execute.tar` (11,425 files, 111 GB). Extract from this folder
  (`tar -xf execute/execute.tar`) to get `execute/region_donor_lab_cps2/...`; `FIGURES/01c_annotation_scores.ipynb` needs only
  `*/neu_*_label_transfer.tsv` and `*/nn_*_label_transfer.tsv`; `FIGURES/01a_annotation.ipynb` needs `CAH_UCI5224_salk/{neuronal,nonneuronal}_subclass.h5ad`.
- External, absolute: `REF_DIR` = `BICAN/data/reference/AIT/BG` (AIT region references + dicts); Wubin's
  HMBA BG pre-print h5ad and `BG_color_palette.xlsx` (step 1); the per-lab inputs of step 1
  (`BICAN/data/aggregated`, deleted); the `anndata_store_path` / `annotations_store_path` args passed to
  SPIDA in the 01 templates (`BICAN/data/{aggregated,annotated}`).

## Order

| Step | Code | Reads | Writes |
|---|---|---|---|
| 1 | `templates/00_add_metadata.ipynb` via `slurm_scripts/add_metadata.sh` (runner step 1), per region | `BICAN/data/aggregated` per-lab CPSfilt tables (deleted), HMBA BG pre-print h5ad, `BG_gene_rename.json` | `data/annotation/BICAN_BG_{REG}_CPSfilt/{REG}.h5ad` |
| 2 | `notebooks/00_combine.ipynb` | the 8 CPSfilt h5ads | `data/annotation/BICAN_BG_ALL/BG_cps_all.h5ad` |
| 3 | `templates/01_region_donor_lab_annot.ipynb` (STH: `_sth`) via `slurm_scripts/region_donor_lab_cpsam_annot{,_sth,_gp}.sh` (runner step 2), per region x donor x lab | CPSfilt h5ad, `AIT_{REF}_filtered.h5ad` (GP: `AIT_GP_noMSN.h5ad`) | `execute/region_donor_lab_cps2/{REG}_{DONOR}_{LAB}/final.h5ad` (Subclass, Group) |
| 4 | `templates/02_region_donor_group_annot.ipynb` (runner step 3), per Subclass within each step-3 output | step-3 `final.h5ad`, `AIT_{REF}_filtered.h5ad` | `.../groups/{Subclass}/final.h5ad`, `joint.h5ad` |
| 5 | `notebooks/02_combine_group_donor.ipynb` | step 3 + 4 outputs, `BG_cps_all.h5ad`, `subclass_to_neighborhood_dict.csv`, `color_scheme.xlsx`, `01b_integration/cell_type_rename_file.csv` | `data/annotation/BICAN_BG_CPS.h5ad` (final nomenclature; last cells, added post-publication) + `.tsv` (pre-print names) |

`run_annotation.ipynb` submits steps 1, 3 and 4. Region -> reference: PU->PU, CAH/CAB/CAT->CA, NAC->NAC,
STH->STH, MGM->MGM1, GP->GP (step 3 GP: `AIT_GP_noMSN`; step 4 GP: `AIT_GP_filtered`). CAT has no UWA7648.

## Provenance checks

- Templates are rebuilt from the executed papermill copies, code-identical to them (md5 of cell sources).
  `annotation/template/01_region_donor_lab_annot.ipynb` has since gained a `gene_panel` cell (Apr 2026
  revision); that cell is not here.
- `region_donor_lab_cpsam_annot_gp.sh` was later repointed to `region_donor_lab_cps2_REV`; restored to
  `cps2`, and checked to reproduce the as-run `execute/region_donor_lab_cps2/GP_UCI2424_ucsd/region_donor_lab_annot.sh`.
- Labels in `data/paper/BICAN_BG_CPS.h5ad` (Subclass, Group, orig_group, Neighborhood, neuron_type) equal
  `data/BICAN_BG_CPS.tsv` (step 5 output) for all 1,482,528 cells. Columns added later by other code:
  `wm_compartment`, `MS_compartment`, `MS_SCORE`, `MS_NORM`, plus m3c/AIT palettes in `uns`.
- References on disk predate the runs that used them (CA/NAC/PU `_filtered` 2025-11-03 13:21-14:32,
  runs from 19:39; `AIT_GP_noMSN` 21:14, GP runs 2025-11-04 02:21).

## Deviations from the code here

- **MGM** step 3 ran 2025-11-02 with an earlier version of `01_region_donor_lab_annot.ipynb`. Only mapping
  thresholds differ (earlier -> version here): cell/cluster count `> 10` -> `> 5`; proportion `> 0.75` ->
  `> 0.8` (Is_Neuron); `> 0.5` -> `> 0.6` (neuronal Subclass, neuronal Group); `> 0.5` -> `> 0.75`
  (non-neuronal Subclass, non-neuronal Group).
- **NAC `ACx_MEIS2_GABA`** step 4 (8 runs, 17 cells each): the saved notebooks end in an error at the
  integration cell, with `cef_column="Cluster"` hard-coded; each still has a `final.h5ad`, which step 5 used.

## Not here

- Code that built `BICAN/data/reference/AIT/AIT_*_filtered.h5ad` and `AIT_GP_noMSN.h5ad`.
- Downstream notebooks (`annotation/notebooks/03_*`, `04_post_cluster`) and executed outputs.
