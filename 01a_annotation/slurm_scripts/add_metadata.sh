#!/bin/bash
# FILENAME = add_metadata_{EXP}.sh 

#SBATCH -A mcb130189
#SBATCH -J add_metadata_{EXP}
#SBATCH -p wholenode
#SBATCH --time=1:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=128gb
#SBATCH -o {ROOT}/01a_annotation/logs/annot/{EXP}/add_metadata.out
#SBATCH -e {ROOT}/01a_annotation/logs/annot/{EXP}/add_metadata.out
#SBATCH --export=ALL

export PATH="/home/x-aklein2/.pixi/bin:$PATH"
cd {ROOT}

pixi run -e preprocessing \
    papermill \
    {ROOT}/01a_annotation/templates/00_add_metadata.ipynb \
    {ROOT}/01a_annotation/execute/{EXP}/notebooks/00_add_metadata_cps.ipynb \
    -p EXPERIMENT {EXP} \
    -p suffix {SUFFIX}

echo "Done"
