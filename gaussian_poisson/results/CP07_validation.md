# CP07 fresh execution — 2026-12-07

Actual local execution (OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1): all six Python validators exited 0.

| Script | Actual selected results |
|---|---|
| verify_hybrid.py | 12 Fock checks; 1000 thermal comparisons; max fidelity error at N=100000 7.778126836e-6; Helstrom residual 3.3306690738754696e-16 |
| verify_rank_split.py | 3262 branching comparisons, 32 direct projectors, 40 complex mark checks, 150 rotating support checks; max direct residual 2.7755575615628914e-16; max normal form residual 1.556465918420197e-15 |
| verify_comparison.py | 200 Stinespring, 210 superposition, 350 thinning, 240 splitting, 1000 scalar cases; max isometry residual 1.205600e-15 |
| verify_weak_noise.py | 350 PSD, 240 polar, 96 purity, 3840 leakage, 2100 symmetric test checks; purity residual 8.881784197001252e-16 |
| verify_degenerate.py | 3840 bridge, 300 Gaussian TV, 500 mode/fidelity checks; max Bures ratio .9259794700476592; max mode/fidelity relative residual 7.511342521639669e-16 |
| verify_lebesgue_audit.py | 100 models, 200 tensor comparisons; max tensor residual 6.357197622840937e-19; mass residual 8.040443311152501e-16; curvature reduction 3.997917048254671 |

No external assessment, interval certification or simulation of full asymptotic channels. No GitHub Actions run.
