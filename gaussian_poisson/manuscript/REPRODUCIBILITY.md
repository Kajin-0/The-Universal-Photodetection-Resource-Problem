# Reproducibility supplement — manuscript R0

The manuscript is self-contained modulo standard Schur–Weyl representation facts, ordinary state-distance inequalities, Gaussian formulas and the published fixed-rank LAN theorem. The validators test finite identities, not the existence of the full asymptotic channels.

Run from gaussian_poisson:
    bash verification/run_all.sh

Flagship validators: verify_rank_split.py (rank detector and mark extraction), verify_degenerate.py (spectral bridge and Gaussian limit), verify_lebesgue_audit.py (exact singular decomposition), verify_hybrid.py (alternate pure-reference proof components). Comparison and weak-noise scripts are retained regression checks for parked companions. All six exited 0 in a fresh local run dated 2026-12-07. See results/CP07_validation.md.

No circuit-level implementation, interval arithmetic, separate independent AI model or full infinite-dimensional channel simulation is claimed.
