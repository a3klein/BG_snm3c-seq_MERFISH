#!/bin/bash
# FILENAME = proseg_v4.sh 

#SBATCH -A mcb130189
#SBATCH -J proseg_Ren40_UCI2424
#SBATCH -p wholenode
#SBATCH --time=0:30:00
#SBATCH --nodes=1
#SBATCH --ntasks=128
#SBATCH --mem=128gb
#SBATCH -o /home/x-aklein2/projects/aklein/BICAN/BG/logs/Ren40/proseg_Ren40_UCI2424.out
#SBATCH -e /home/x-aklein2/projects/aklein/BICAN/BG/logs/Ren40/proseg_Ren40_UCI2424.out
#SBATCH --export=ALL


module load modtree/cpu
module list

export PATH="/home/x-aklein2/.pixi/bin:$PATH"
cd /anvil/projects/x-mcb130189/aklein/SPIDA

####
echo "Running ProSeg V3.8"
####

PREFIX=proseg_fv38

# # SEGMENTATION
# pixi run -e preprocessing \
#     python -m spida.S run \
#     proseg \
#     202506301111_20250630M210BICANRen40_VMSC32010 \
#     region_UCI2424Q04NAC \
#     --input_dir /home/x-aklein2/projects/aklein/BICAN/data/segmented/202506301111_20250630M210BICANRen40_VMSC32010/cellpose/ \
#     --output_dir /home/x-aklein2/projects/aklein/BICAN/data/segmented/202506301111_20250630M210BICANRen40_VMSC32010/${PREFIX} \
#     --kwargs \
#     voxel-layers=7 \
#     ncomponents=10 \
#     enforce-connectivity=True \
#     nuclear-reassignment-prob=0.05 \
#     cell-compactness=0.05 \
#     diffusion-probability=0.01

# # LOAD PROSEG SEGMENTATION
# pixi run -e preprocessing \
#     python -m spida.S load_segmentation_region \
#     202506301111_20250630M210BICANRen40_VMSC32010 \
#     region_UCI2424Q04NAC \
#     /home/x-aklein2/projects/aklein/BICAN/data/segmented/202506301111_20250630M210BICANRen40_VMSC32010/${PREFIX} \
#     --type proseg \
#     --prefix_name ${PREFIX} \
#     --plot

# # FILTERING 
# pixi run -e preprocessing \
#     python -m spida.P filter_cells_region \
#     202506301111_20250630M210BICANRen40_VMSC32010 \
#     region_UCI2424Q04NAC \
#     ${PREFIX} \
#     --seg_fam proseg \
#     --plot \
#     --cutoffs_path /anvil/projects/x-mcb130189/aklein/BICAN/BG/BG_paper/config/BG_config_v1/filtering_cutoffs_proseg.json

# # SETUP ADATA 
# pixi run -e preprocessing \
#     python -m spida.P setup_adata_region \
#     202506301111_20250630M210BICANRen40_VMSC32010 \
#     region_UCI2424Q04NAC \
#     ${PREFIX} \
#     --suffix _filt \
#     --plot

# ALLCOOLS Integration 
pixi run -e preprocessing python src/spida/I/main.py allcools-integration-region \
    202506301111_20250630M210BICANRen40_VMSC32010 \
    region_UCI2424Q04NAC \
    ${PREFIX} \
    /home/x-aklein2/projects/aklein/BICAN/data/reference/AIT/AIT_NAC_filtered.h5ad \
    --gene_rename_dict /home/x-aklein2/projects/aklein/BICAN/data/reference/AIT/BG_gene_rename.json \
    --max_cells_per_cluster 3000 \
    --min_cells_per_cluster 20 \
    --top_deg_genes 50 \
    --rna_cell_type_column Subclass \
    --qry_cluster_column base_leiden \
    --run_joint_embeddings \
    --plot
