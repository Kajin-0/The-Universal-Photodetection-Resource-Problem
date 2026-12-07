# Canonical state — 2026-12-07

**CP13: Round-2 proof repairs, fixed-reference array/two-scale theorem and compact-local minimax MSE transfer complete.** Source: CP01–13. This branch preserves the standalone December 7 research, not a revision of older temporal-information manuscripts.

## Flagship candidate
For a finite-dimensional C² two-sided open family rho(x), known fixed rho0, compact local u and x=u/sqrt(N), the iid N-copy experiment is asymptotically equivalent in both directions (uniform half trace distance under parameter-independent CPTP maps) to G_u tensor Pi_{E(u)}. P=supp rho0, Q=I-P, A=rho0|P, B(u)=Q D rho(0)[u] P. E(u)= Q D²rho(0)[u,u] Q/2 - B(u) A^{-1} B(u)* >=0. Pi_E = exp(-tr E) direct sum over k>=0 of E^{tensor k}/k! on ordered marks (not symmetric Fock space). G comprises population Gaussians, equal-positive-eigenvalue classical complex Gaussians, displaced thermal modes for unequal positive eigenvalues, and coherent support–kernel modes. CP05 gives explicit parameters.

## Extension at fixed reference
Uniform array block expansions A_N=A+H/sqrt(N)+o(N^-1/2), B_N=B/sqrt(N)+o(N^-1/2), W_N=F/N+o(N^-1) imply the same two-way limit with arbitrary bounded coefficient functions. Auxiliary realizability with M=sqrt(F) uses a compact coordinate box, not parameter-dependent channels. Includes cone-restricted linear inward shifts v/N alongside tangential u/sqrt(N), F=E_x(u)+Q D_y[v]Q. Fixed compact local squared-error minimax risk transfers by convex-hull projection. See CP13.

## Proof dependency
CP06 exact Schur complement / established quantum Lebesgue decomposition -> CP02 mark-preserving collective rank detector and reverse random insertion -> fixed-rank canonical tangent family -> published simple-positive-spectrum LAN -> CP05 baseline-exact spectral replacement bridge and heterodyne classicalization for closing positive gaps. CP01 supplies an alternate pure-reference Fock construction. CP02 rank-splitting O(N^-1/3) under C³; CP01 pure-reference O(N^-1/2); no full hybrid polynomial rate at positive degeneracy. CP05 three-point fidelity criterion excludes ordinary fixed-covariance linear Gaussian shifts when E is nonzero on a symmetric neighborhood.

## Attribution
Fujiwara–Yamagata (Bernoulli 2020) already establish noncommutative Lebesgue decomposition, tensor singular mass and contiguity machinery. Tsang (Quantum 2021) establishes quantum Poisson information. Lahiry–Nussbaum (Bernoulli 2024) supply fixed-rank strong LAN under simple positive spectrum. Weak Schur rank tests and Gaussian components are prior art. Candidate novelty: two-way hybrid extraction retaining noncommuting singular marks while preserving regular information, and the degeneracy bridge. Comprehensive historical priority not established.

## Single-paper publication strategy
The user explicitly rejected multiple manuscript deliverables. R2 integrates CP03's pure-reference exact conversion theorem (arbitrary-channel necessity and constructive sufficiency, zero-deficiency compactness, scalar resource order, mutual conversion and finite SDP) into the flagship. The introduction distinguishes rotation from true leakage using exactly identical reference-basis count distributions. CP04 concerns a different weak-noise channel experiment and remains internal research notes, not a second paper or a dependency. No separate submission or companion paper is planned.

## Scope / risks
Known fixed reference, finite dimension, iid copies (including fixed-reference row-wise arrays), bounded local coefficient sets; original C² two-sided theorem plus mixed N^-1/2 and N^-1 cone-boundary scaling. No generic finite-count limit at N^-1/2 for linear inward shifts. No general moving reference spectra, infinite-dimensional extension, arbitrary correlated probes, unknown-reference localization, derivative convergence of Fisher information or general unbounded-loss/expanding-neighborhood risk transfer. Compact-local squared-error minimax transfer proved. No experimental validation, optimal circuit or overall degenerate-spectrum rate. Preserve all older manuscripts.

## Research ambition and falsifiability
Owner directive: all research must aim at highly significant, original and strongly falsifiable results, not routine incremental work. Follow the explicit selection, hostile-test and stop/pivot protocol in AGENTS.md. Assess significance independently of correctness and publication readiness; preserve negative results and do not inflate claims. CP11 repairs were completed in CP12; new work must have a substantive scientific rationale, not a desire to raise a score.

## External-facing publication isolation
Owner directive: all checkpoint and revision labels, usernames, repositories, commit IDs, internal links, and private research references stay in internal documentation only. External materials and filenames must be self-contained, descriptive and anonymous. See AGENTS.md for required preflight. The scientific source remains unchanged; the sole current external filename is Gaussian_Poisson_Local_Asymptotic_Equivalence.pdf.

## Next work order
Read CP13 and canonical manuscript/main.tex, blob 3b41fdaeb7f639d0fcd4fea8ec8f6cb05c2e0bca. All six supplied Round-2 checklist items addressed, new two-scale extension and compact-local MSE consequence proved; targeted component checks and 15-page build/inspection passed. Sole public PDF Gaussian_Poisson_Local_Asymptotic_Equivalence.pdf; Anonymous. Do not display internal labels in external materials. No submission or official rating/independent re-review. Freeze unless substantive issue identified; investigate moving-spectrum crossover or unknown-reference localization only under the high-significance and falsifiability gate. Preserve main and historical checkpoints.
