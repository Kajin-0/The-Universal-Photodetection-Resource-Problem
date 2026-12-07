# Canonical state — 2026-12-07

**CP16: sharp scalar minimax excess-risk exponent, finite-strength nonattainment and exact finite-copy witnesses established.** Source: CP01–16.

## Flagship candidate
For a finite-dimensional C² two-sided open family rho(x), known fixed rho0, compact local u and x=u/sqrt(N), the iid N-copy experiment is asymptotically equivalent in both directions (uniform half trace distance under parameter-independent CPTP maps) to G_u tensor Pi_{E(u)}. P=supp rho0, Q=I-P, A=rho0|P, B(u)=Q D rho(0)[u] P. E(u)= Q D²rho(0)[u,u] Q/2 - B(u) A^{-1} B(u)* >=0. Pi_E = exp(-tr E) direct sum over k>=0 of E^{tensor k}/k! on ordered marks (not symmetric Fock space). G comprises population Gaussians, equal-positive-eigenvalue classical complex Gaussians, displaced thermal modes for unequal positive eigenvalues, and coherent support–kernel modes. CP05 gives explicit parameters.

## Extension at fixed reference
Uniform array block expansions A_N=A+H/sqrt(N)+o(N^-1/2), B_N=B/sqrt(N)+o(N^-1/2), W_N=F/N+o(N^-1) imply the same two-way limit with arbitrary bounded coefficient functions. Auxiliary realizability with M=sqrt(F) uses a compact coordinate box, not parameter-dependent channels. Includes cone-restricted linear inward shifts v/N alongside tangential u/sqrt(N), F=E_x(u)+Q D_y[v]Q. Fixed compact local squared-error minimax risk transfers by convex-hull projection. See CP13.

## Sharp scalar operational estimation law
For |u|<=T and scalar pure-reference strengths a,b, minimax squared risk R* lies between M=max r² exp(-4ar²) and M+(1+2T sqrt(a))²/b; b->infty exact M, with 1/(4ae) when T>=1/(2 sqrt(a)). Count-conditioned observable X_s=s(P_s-P_-s) attains the bound; s=clipped sqrt(K/b). Strict improvement for every finite increase b2>b1 whenever R*(a,b1)>M, via least favorable symmetric priors, Poisson moments and incompatible cat-space actions. Both sectors beat respective single sectors for T>pi/(2 sqrt(a(e-1))). Finite-strength prior-max Sylvester formula with rigorous mesh/tail error; no closed elementary formula or numerically optimized full minimax value claimed. Same radial coefficient does not specify minimax risk. CP16 strengthens nonattainment for a>0,T>=1/(2 sqrt(a)) at all finite b, with sharp R*-1/(4ae)=Theta(1/b) via two-radius overlap. Smaller-interval phase diagram open. Explicit finite-copy fidelity formulas and optical tests added. See CP15–16.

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
Owner directive: all checkpoint and revision labels, usernames, repositories, commit IDs, internal links, and private research references stay in internal documentation only. External materials and filenames must be self-contained, descriptive and anonymous. See AGENTS.md for required preflight. The sole current external filename is Gaussian_Poisson_Local_Asymptotic_Equivalence.pdf.

## Next work order
Canonical source manuscript/main.tex blob e441cce3bf8f4887157ea6ef8fa540f54abad70a; sole external PDF Gaussian_Poisson_Local_Asymptotic_Equivalence.pdf, 20 pages, Anonymous. CP16 addresses all five latest review requests, strengthens the proposed nonattainment result to a sharp inverse-b excess-risk exponent, and records actual verification. Freeze unless substantive defect or priority collision; subsequent moving-spectrum work must pass the high-significance and falsifiability gate. No new official rating or submission. Preserve main and prior tracks; no internal labels in public deliverables.
