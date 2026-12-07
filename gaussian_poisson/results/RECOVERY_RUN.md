# Recovery rerun — 2026-12-07

All six recovered Python scripts executed in the current local analysis environment, OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1, exit status 0 for each. No GitHub Actions execution claimed.

| Validator | Selected actual results |
|---|---|
| verify_hybrid.py | 12 Fock sectors; 1000 thermal comparisons; 60 pairs x 4 sample sizes; max fidelity error at N=100000 7.778126836e-6 |
| verify_rank_split.py | 3262 hook ratios; 32 direct projectors; 40 complex mark checks; 150 rotating-support cases; max direct residual 2.7755575615628914e-16 |
| verify_comparison.py | 200 Stinespring tests; 210 superposition; 350 thinning; 240 coherent splitting; 1000 scalar cases; max isometry residual 1.205600e-15 |
| verify_weak_noise.py | 350 PSD tests; 240 polar checks; 96 purity identities; 3840 leakage inequalities; 2100 symmetric-test inequalities; max purity residual 8.881784197001252e-16 |
| verify_degenerate.py | 3840 bridge checks; 300 Gaussian TV checks; 500 mode/fidelity checks; max Bures error/bound .9259794700476592 |
| verify_lebesgue_audit.py | 100 models; 200 tensor comparisons; max Frobenius residual 6.357197622840937e-19; singular mass residual 8.040443311152501e-16; exact reported CP06 output reproduced |

Floating-point component tests only. No interval certification, full asymptotic channel simulation, external assessment or proof assistant certification. Original per-checkpoint ZIPs not reconstructed.
