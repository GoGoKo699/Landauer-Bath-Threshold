# Scientific account

[Home](../README.md)

For an entry through thermodynamic concepts and the selected Vinjanampathy–Anders review, use the [learning guide](../learning/README.md), [source bridge](../learning/ANCHOR_BRIDGE.md), and [30-milestone map](../learning/MILESTONES.md). The route below leads directly through the authoritative scientific account.

The [general gap criterion](bounded_gaps.md) classifies reversible reset for any sequence of independent Gibbs qubits with uniformly bounded gaps. When all gaps approach one positive value, the centered spread and the resonance of that limiting gap determine attainability. The paired threshold gives an alternative proof and a virtual-qubit implementation in that architecture. At finite positive collective detuning, the heat frontier gives the exact cost as a function of the allowed half-diamond error.

## Connected reading route

1. [Model and conventions](model.md) defines the apparatus, heat, population error, half-diamond error and fixed parameters.
2. [Arbitrary bounded gaps](bounded_gaps.md) derives the general test, proves when sorting attains it and distinguishes shared drift from variation across a bath.
3. [Threshold theorem](theorem.md) states the exact equivalence and the finite certificates used in its proof.
4. [Spectral obstruction](spectral_obstruction.md) derives a bound that applies to every global unitary.
5. [Small-gap compression](compression.md) constructs a complete permutation, including its heat-controlled overflow, and proves the uniform joint limit.
6. [Paired bath](paired_bath.md) embeds the compression into the thermally occupied one-excitation sectors without measurement or auxiliary memory.
7. [Critical heat](critical_heat.md) gives the sharp heat curve, a matching sorter, and a converse for arbitrary vanishing error.
8. [Accuracy–heat frontier](accuracy_heat_frontier.md) uses the same counts to attain the worst-input heat for each allowed channel error and identifies the reversible partial-reset points.
9. [A growing memory at resonance](growing_memory.md) replaces the fixed dimension by a square-root number of memory qubits, proving a strict excess over the smooth heat-capacity estimate.
10. [Physical interpretation](interpretation.md) explains why formal spectral density and thermodynamic reversibility are different requirements.

Each proof has one authoritative home. The theorem page collects its consequences without replacing the detailed arguments.

## Proof dependencies

| Claim | Main input | Authoritative proof |
|---|---|---|
| General gap criterion and centered spread | Ordered spectra, Fourier bounds, counting across one-bit transitions and uniform heat control | [Bounded gaps](bounded_gaps.md) |
| Finite all-unitary heat obstruction S1 | Unitary spectral invariance, eigenvalue trace-norm inequality, exact Landauer identity, Pinsker | [Spectral obstruction](spectral_obstruction.md) |
| Finite complete-channel compression C1 | Cumulative binomial dimensions and a completed basis permutation | [Compression](compression.md) |
| Uniform small-gap attainability | Exact thermal log-odds and a moderate-deviation cutoff | [Compression](compression.md) |
| Physical paired-bath realization P1 | Orthogonal activity sectors and a binomial occupation tail | [Paired bath](paired_bath.md) |
| Necessary-and-sufficient threshold T1 | S1, C1 and P1 | [Theorem](theorem.md) |
| Exact critical heat and resonance | Gaussian shell counting and penalized spectral rearrangement | [Critical heat](critical_heat.md) |
| Optimal heat at a fixed channel error and arithmetic saturation | Real failure penalties, thermal control of Weyl averaging, and Fourier coefficients of the shell count | [Accuracy–heat frontier](accuracy_heat_frontier.md) |
| Growing-memory excess at resonance | Binomial rank comparison, reference-safe sorting and a within-shell average | [Growing memory](growing_memory.md) |
| Dense available gaps with finite heat excess | Virtual energy-difference grid and S1 | [Theorem](theorem.md#a-dense-gap-regime-that-still-has-excess-heat) |

For attribution and comparison, use [Related work](../references/RELATED_WORK.md) and the [source register](../references/LITERATURE.md). For numerical evidence, use [Verification](../verification/README.md). Finite computations inspect the stated formulas and constructions; the asymptotic and all-unitary quantifiers are supplied by the written proofs.
