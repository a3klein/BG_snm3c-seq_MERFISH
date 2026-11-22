# Patch-seq raw data belong to the collaborators and are not distributed with this repository.
library(Matrix)

rdata_path <- "../../data/fs_neurons/patchseq_raw/20260506_RSC-204-403_macaque_patchseq_star2.7_cpm.Rdata"
out_dir    <- "../../data/fs_neurons/patchseq_raw/patchseq_cpm_mtx"
dir.create(out_dir, showWarnings = FALSE)

load(rdata_path)  # loads cpmR: genes x cells matrix

# Convert to sparse and write in Matrix Market format (genes x cells)
cpm_sparse <- as(cpmR, "CsparseMatrix")
writeMM(cpm_sparse, file.path(out_dir, "matrix.mtx"))

write(rownames(cpmR), file.path(out_dir, "features.txt"))
write(colnames(cpmR), file.path(out_dir, "barcodes.txt"))

cat("Done. Wrote to:", out_dir, "\n")
cat("Dims: genes =", nrow(cpmR), ", cells =", ncol(cpmR), "\n")
