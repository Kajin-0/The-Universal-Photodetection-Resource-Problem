#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for f in verify_hybrid.py verify_rank_split.py verify_comparison.py verify_weak_noise.py verify_degenerate.py verify_lebesgue_audit.py; do
  printf '\n=== %s ===\n' "$f"
  python3 "$f"
done
