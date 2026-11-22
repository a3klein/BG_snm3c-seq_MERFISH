# Image processing: raw MERSCOPE data -> CPS-filtered spatialdata stores

SLURM scripts that built the per-section spatialdata stores with [SPIDA](https://github.com/a3klein/SPIDA)
(v0.0.1), segmented cells, and produced the CPS cell tables used throughout the paper. 62 sections: 8 regions x 4
donors x 2 labs (Salk experiments named by region, UCSD experiments `Ren35`-`Ren42`; CaT has no UWA7648).
Built by `BICAN/BG/cleanup/27_build_image_processing.py` from the scripts as run.

## Steps

Per section (`sections/<experiment>/<donor>/`, chained by `bash chain.sh`):

| Script | Does |
|---|---|
| `1_start.sh` | `spida.S ingest-region`: builds the section's spatialdata store from the raw MERSCOPE output |
| `2_decon_DAPI.sh`, `2_decon_PolyT.sh` | deconwolf deconvolution of the DAPI and PolyT images (GPU) |
| `3_cellpose.sh` | Cellpose-SAM segmentation (nuclei DAPI, cytoplasm PolyT, deconvolved images); loads the masks and deconvolved images into the store. Also builds the earlier `cellpose_SAM` cell table (superseded by CPS below) |
| `4_proseg.sh` | ProSeg segmentation seeded by Cellpose (alternative segmentation; not used in the paper) |

Per region (`cps/`), after all its sections:

| Script | Does |
|---|---|
| `rethresh_cp2_<REGION>.sh` | **CPS**: re-loads the Cellpose-SAM masks as `CPS`, filters cells with `config/BG_config_v1/filtering_cutoffs_cp2.json`, sets up the cell table (`CPSfilt`) |
| `agg_<REGION>.sh` | `combine-datasets` per region and lab -> `BICAN_BG_<REGION>_<lab>_CPSfilt`, the input of `01a_annotation/` |

The per-section QC thresholds actually applied are in `data/paper/qc_cutoffs.json`.

## Notes

- Paths are absolute paths on the authors' cluster (raw data, segmentation output, logs, SPIDA checkout); the
  raw MERSCOPE data are on the Brain Image Library (https://doi.org/10.35077/g.1194).
- `rethresh_cp2_*.sh` were regenerated from their generator template with every section enabled (the originals
  had been partly commented out after reruns; all their active commands are unchanged). `chain.sh` changes into
  its own folder; filtering cutoffs point at `config/BG_config_v1/`.
