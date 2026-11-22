# STR FS PTHLH-PVALB GABA neurons: matrix vs striosome

Matrix / striosome identity of striatal FS PTHLH-PVALB interneurons across MERFISH, snm3C-seq, HMBA snRNA-seq and
Patch-seq, and its electrophysiological and transcriptional correlates. Inputs of `FIGURES/05_fs_analysis.ipynb`.
Built by `BICAN/BG/cleanup/32_build_fs_neurons.py` from `revision/fs_neurons/`. Run everything in order with
`python run_all.py` (papermill; executed copies go to `executed/`). Outputs: `data/fs_neurons/`.

| Step | Notebooks | Does |
|---|---|---|
| 0 | `00_merfish/01_cluster_fs` | MERFISH FS neurons: embedding by region and compartment |
| 1 | `01_snm3c/00-02` | snm3C FS cells get a compartment from the MERFISH FS cells they map to (`01b_integration/snm3c`; >= 2 FS mappings, striosome fraction >= 0.2; the as-run code used >= 3); subset gene / 100 kb mC; cluster |
| 2 | `02_ait/00-01` | same for HMBA FS cells (`01b_integration/hmba`; threshold 0.225); subset and cluster |
| 3 | `03_snm3c_ait/00-01` | snm3C x HMBA FS integration; regional distribution |
| 4 | `04_patchseq/00-04` | Patch-seq FS neurons: read, cluster, integrate with snm3C and HMBA, compartment label transfer and concordance |
| 5 | `05_functional/00-02` | ephys features and DEGs (DESeq2) matrix vs striosome; Patch-seq gene expression |

Several notebooks update their inputs in place (`03_snm3c_ait/00`: the HMBA and mCH h5ads; `04_patchseq/04`:
`patchseq_clustered.h5ad`), so run in order.

**Patch-seq data are the collaborators' and are not distributed.** `04_patchseq/00` and `convert_patchseq_rdata.R`
document how the input was built (expected under `data/fs_neurons/patchseq_raw/`); steps 4-5 need
`data/fs_neurons/patchseq_STR_FS.h5ad`. External inputs (absolute paths): snm3C h5ads and annotations, HMBA
references.

Difference from the as-run code: compartments came from earlier snm3C -> MERFISH and HMBA -> MERFISH mappings; this
version uses `01b_integration/` for consistency with the rest of the repository, so results differ from the
published ones.
