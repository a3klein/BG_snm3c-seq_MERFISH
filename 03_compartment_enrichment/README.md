# Matrix / striosome compartment enrichment (genes)

Gene-level enrichment along the matrix - striosome axis, from the regions in `02_regions/`. Cell-type enrichment
is computed inside `FIGURES/03a_cell_type_enrichment.ipynb`; this folder produces the inputs of
`FIGURES/03b_gene_enrichment.ipynb`. Built by `BICAN/BG/cleanup/25_build_compartment_enrichment.py` from
`revision/compartment_enrichment/gene_mat_v_str.ipynb`.

| Step | Notebook | Writes (`data/compartment_enrichment/`) |
|---|---|---|
| 1 | `notebooks/00_tag_transcripts.ipynb` | `gene_ms_<region>_<donor>_<lab>.parquet`: transcripts in matrix / striosome polygons with `type`, `MS_SCORE` (distance to the opposite compartment; negative in striosomes), `MS_NORM`, `in_cell` (soma / neurite) |
| 2 | `notebooks/01_gene_enrichment.ipynb` | `ms_counts.pkl`: per-gene `MS_NORM` profiles (10% downsample per section, area-normalised) |
| 3 | same notebook | `gene_testing_results.pkl`: per-section matrix vs striosome L2FC, one-sample t-test, BH |

Striatal regions only (CAB, CAH, CAT, NAC, PU). Inputs: `data/paper/transcripts`,
`data/regions/region_geometries_cps.parquet`, the paper h5ad.

Difference from the as-run code: step 1 read the transcripts from the spatialdata stores; it now reads
`data/paper/transcripts` (the same transcripts). Checked on CAT UCI2424 ucsd: rows, compartment and soma / neurite
splits, per-gene counts and `MS_SCORE` values identical to the published file.
