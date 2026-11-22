#!/bin/bash
# ─────────────────────────────────────────────────────────────────────────────
# submit_snm3c.sh — SLURM array submission for snm3C → MERFISH imputation
#
# One array task per group_name (brain_region:merfish_donor:cell_class).
# Each task runs notebooks 01–05 via papermill for that group.
# The snm3C side uses ALL BICAN donors for the given region.
#
# Usage:
#   bash submit_snm3c.sh           # generate groups.txt + submit array
#   bash submit_snm3c.sh --dry-run # generate groups.txt, print sbatch command only
# ─────────────────────────────────────────────────────────────────────────────

SNM3C_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"   # 01b_integration/snm3c
SPIDA_DIR="$(cd "${SNM3C_DIR}/../.." && pwd)"   # repo root (pixi env)
LOG_DIR="${SNM3C_DIR}/logs"
GROUPS_FILE="${SNM3C_DIR}/groups.txt"
DRY_RUN=0

for arg in "$@"; do
    [ "$arg" = "--dry-run" ] && DRY_RUN=1
done

mkdir -p "${LOG_DIR}"

# ── generate groups.txt if not present ───────────────────────────────────────
if [ ! -f "${GROUPS_FILE}" ]; then
    echo "Generating ${GROUPS_FILE}..."
    cd "${SPIDA_DIR}"
    pixi run -e preprocessing python3 -c "
import sys
sys.path.insert(0, '${SNM3C_DIR}')
from run_papermill import get_all_groups
groups = get_all_groups()
with open('${GROUPS_FILE}', 'w') as f:
    for g in groups:
        f.write(g + '\n')
print(f'Wrote {len(groups)} groups to ${GROUPS_FILE}')
"
fi

N_GROUPS=$(wc -l < "${GROUPS_FILE}")
echo "Submitting ${N_GROUPS} jobs"

if [ "${DRY_RUN}" -eq 1 ]; then
    echo "[dry-run] would submit: sbatch --array=1-${N_GROUPS} ..."
    echo "Groups:"
    cat "${GROUPS_FILE}"
    exit 0
fi

# ── submit array ──────────────────────────────────────────────────────────────
sbatch <<EOF
#!/bin/bash
#SBATCH -A mcb130189
#SBATCH -J snm3c_imputation
#SBATCH -p shared
#SBATCH --time=2:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=96gb
#SBATCH --array=1-${N_GROUPS}
#SBATCH -o ${LOG_DIR}/snm3c_%a.out
#SBATCH -e ${LOG_DIR}/snm3c_%a.err
#SBATCH --export=ALL

export PATH="/home/x-aklein2/.pixi/bin:\${PATH}"
cd ${SPIDA_DIR}

GROUP=\$(sed -n "\${SLURM_ARRAY_TASK_ID}p" ${GROUPS_FILE})

echo "=== Task \${SLURM_ARRAY_TASK_ID}: \${GROUP} ==="
echo "Node: \$(hostname)"
echo "CPUs available: \$(nproc)"
echo "Start: \$(date)"

pixi run -e preprocessing python3 ${SNM3C_DIR}/run_papermill.py --group "\${GROUP}"

echo "End: \$(date)"
echo "Exit code: \$?"
EOF

echo "Array job submitted. Monitor with: squeue -u \${USER} -n snm3c_imputation"
echo ""
echo "To resubmit a specific group after failure:"
echo "  pixi run -e preprocessing python3 ${SNM3C_DIR}/run_papermill.py --group 'CaB:UCI2424:Neuron'"
echo ""
echo "To regenerate groups.txt (e.g. after data changes):"
echo "  rm ${GROUPS_FILE} && bash submit_snm3c.sh --dry-run"
