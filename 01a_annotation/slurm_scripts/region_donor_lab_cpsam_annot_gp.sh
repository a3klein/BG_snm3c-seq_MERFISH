#!/bin/bash
# FILENAME = group_annot.sh 

#SBATCH -A mcb130189
#SBATCH -J cps_{EXP}_{DONOR}_lab_annot
#SBATCH -p wholenode
#SBATCH --time=3:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=128gb
#SBATCH -o {ROOT}/01a_annotation/logs/annot/region_donor_lab_cps/{EXP}_{DONOR}.out
#SBATCH -e {ROOT}/01a_annotation/logs/annot/region_donor_lab_cps/{EXP}_{DONOR}.out
#SBATCH --export=ALL

export PATH="/home/x-aklein2/.pixi/bin:$PATH"
cd {ROOT}

pixi run -e preprocessing \
    papermill \
    {ROOT}/01a_annotation/templates/01_region_donor_lab_annot.ipynb \
    {ROOT}/01a_annotation/execute/region_donor_lab_cps2/{EXP}_{DONOR}_{LAB1}/integrate.ipynb \
    -p EXP {EXP} \
    -p REF_EXP {REF_EXP} \
    -p DONOR {DONOR} \
    -p LAB {LAB1} \
    -p spatial_adata_path {ROOT}/data/annotation/BICAN_BG_{{EXP}}_CPSfilt/{{EXP}}.h5ad \
    -p ref_adata_path {REF_DIR}/AIT_GP_noMSN.h5ad \
    -p save_path {ROOT}/01a_annotation/execute/region_donor_lab_cps2 \
    -p image_path {ROOT}/01a_annotation/execute/region_donor_lab_cps2 \
    -k preprocessing

pixi run -e preprocessing \
    papermill \
    {ROOT}/01a_annotation/templates/01_region_donor_lab_annot.ipynb \
    {ROOT}/01a_annotation/execute/region_donor_lab_cps2/{EXP}_{DONOR}_{LAB2}/integrate.ipynb \
    -p EXP {EXP} \
    -p REF_EXP {REF_EXP} \
    -p LAB {LAB2} \
    -p DONOR {DONOR} \
    -p spatial_adata_path {ROOT}/data/annotation/BICAN_BG_{{EXP}}_CPSfilt/{{EXP}}.h5ad \
    -p ref_adata_path {REF_DIR}/AIT_GP_noMSN.h5ad \
    -p save_path {ROOT}/01a_annotation/execute/region_donor_lab_cps2 \
    -p image_path {ROOT}/01a_annotation/execute/region_donor_lab_cps2 \
    -k preprocessing

