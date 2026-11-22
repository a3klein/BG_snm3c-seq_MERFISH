# snm3C / HMBA -> MERFISH integration

Templates for integrating the MERFISH cells with two references, and imputing from them:

- `snm3c/` — snm3C-seq (gene-level mCH / mCG) -> MERFISH. The snm3C side uses all donors of a region.
- `hmba/` — HMBA AIT snRNA-seq -> MERFISH.

Both pipelines have the same shape. `FIGURES/01b_integration.ipynb` plots their outputs. Templates only: no
outputs or results are included.

## Steps

| Notebook | Does |
|---|---|
| `00.select_features.ipynb` | MERFISH gene panel -> `template/merfish_genes.txt`; lists the run groups |
| `template/01.get_adata.ipynb` | load reference + MERFISH cells for one group, select features |
| `template/02.merge_and_pca.ipynb` | merge modalities, PCA |
| `template/03.integration.ipynb` | integrate and transfer labels |
| `template/04.embedding.ipynb` | joint embedding (`merged_embedded.h5ad`) |
| `template/05.impute.ipynb` | impute reference features onto MERFISH cells |
| `06.aggregate_results.ipynb` | combine all groups' label-transfer and QC tables |

One group = `{brain_region}:{donor}:{cell_class}` (cell_class Neuron / Nonneuron), MERFISH replicates pooled.

## Running

From the repo root:

```bash
bash 01b_integration/snm3c/submit_snm3c.sh --dry-run     # write groups.txt, show the array
bash 01b_integration/snm3c/submit_snm3c.sh               # SLURM array, one task per group
pixi run -e preprocessing python 01b_integration/snm3c/run_papermill.py --group CaB:UCI2424:Neuron   # one group
```

`run_papermill.py` runs 01-05 with papermill from the repo root (`--cwd`); outputs go to
`snm3c/snm3c_MERFISH.integration/<group>/` (override with `SNM3C_OUT_DIR`) and
`hmba/HMBA_Merfish.integration/<group>/` (`HMBA_OUT_DIR`). Same for `hmba/` with `submit_hmba.sh`.

## Inputs

- MERFISH: `data/BICAN_BG_ALL.h5ad` (needs `obs` `brain_region_corr`, `donor`, `pass_qc`, `is_neuron`,
  `Subclass`, `Group`). Not distributed in this repo.
- snm3C: `BG.gene-CHN.h5ad`, `BG.gene-CGN.h5ad` and `clustering/100kb/annotations.tsv` (absolute paths in
  `snm3c/template/01.get_adata.ipynb`).
- HMBA: per-region AIT references (`AIT_{CA,PU,NAC,MGM1,STH}_filtered.h5ad`, `AIT_GP_noMSN.h5ad`; absolute
  `AIT_DIR` in `hmba/template/01.get_adata.ipynb`), renamed to the final nomenclature with
  `cell_type_rename_file.csv` (pre-print -> final names).
