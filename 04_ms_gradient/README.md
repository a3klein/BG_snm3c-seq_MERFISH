# mCH along the matrix - striosome axis

mCH inputs of `FIGURES/04a_ms_degs.ipynb` (and `plot_gradients`): snm3C gene mCH imputed onto MERFISH cells, and
matrix vs striosome mCH pseudobulks. The snm3C -> MERFISH cell mapping is the output of `01b_integration/snm3c`
(`ALL_mC_MERFISH_Subclass_Restrict.csv`). Built by `BICAN/BG/cleanup/26_build_ms_gradient.py`.

| Step | Code | Writes (`data/ms_gradient/`) |
|---|---|---|
| 1 | `notebooks/00_impute_mch.ipynb` | `BG_mCH_Imp_SubR.h5ad`: per MERFISH cell, mean gene mCH of the snm3C cells mapped to it |
| 2 | `notebooks/01_pseudobulk_mch.ipynb` | `ms_mch_pb/<region>/<level>/<cell type>_{meta,counts}.csv`: mean mCH per region x cell type x donor x compartment (>= 5 snm3C cells) |
| 3 | `notebooks/02_mch_delta_fractions.ipynb` | `mch_delta_fractions.csv`: per gene, matrix - striosome mean mCH |
| 4 | `notebooks/03_deseq2.ipynb` | `deseq/DEG_results_*.csv`: matrix vs striosome DESeq2 per region x cell type (pseudobulk per donor x lab, `~donor + group`), collapsed across regions, filtered by HMBA reference detection (>= 10%) |

Step 4 is independent of steps 1-3. `FIGURES/04a_ms_degs.ipynb` only loads and plots these outputs.

Inputs: `01b_integration/snm3c` output (above), `data/paper/BICAN_BG_CPS.h5ad`, the snm3C gene mCH fractions
`BG.gene-CHN.h5ad` and the HMBA basal ganglia reference h5ad (absolute paths; external). Steps 1 and 2 each peak at ~40-50 GB (the dense snm3C matrix).

Difference from the as-run code: the published panels used an earlier snm3C -> MERFISH mapping (neuron-only, on
the paper labels); this version uses `01b_integration/snm3c` for consistency with the rest of the repository, so the
mCH results differ from the published ones.
