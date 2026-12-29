# Related work and the scope of the threshold

[Home](../README.md) · [Theorem](../science/theorem.md) · [Source guide](LITERATURE.md) · [BibTeX](references.bib)

The question here is whether a **prescribed sequence of thermal baths** permits erasure at asymptotically reversible heat cost. For [arbitrary bounded gaps](../science/bounded_gaps.md), a compact-frequency criterion decides attainability for independent thermal qubits. The more specialized bath contains $`N`$ pairs with gaps $`\Delta\pm\delta_N`$, where $`\delta_N\to0`$. For a fixed maximally mixed $`d`$-level memory and a nonresonant baseline, the [threshold theorem](../science/theorem.md#t1-exact-attainability-threshold) identifies the necessary and sufficient condition

```math
N(\delta_N/\Delta)^2\longrightarrow\infty.
```

The threshold combines a bound valid for **every allowed joint unitary** with a matching construction above the threshold scale. The [critical heat curve](../science/critical_heat.md) supplies the exact optimal heat at finite positive collective detuning. Finite-bath optimization, the Landauer identity, virtual qubits, and homogeneous-bath resonance are established ingredients.

## Foundations used by the proof

The exact entropy balance is inherited from [RW14](LITERATURE.md#rw14), with the earlier entropy-production formulation in [ELV10](LITERATURE.md#elv10):

```math
\beta Q-\ln d+S(\sigma_S)
=I(S:B)_\sigma+D(\sigma_B\Vert\tau_B)
=D(\sigma_{SB}\Vert\sigma_S\otimes\tau_B).
```

The [spectral obstruction](../science/spectral_obstruction.md) combines this identity with the ordered-eigenvalue trace-norm inequality [Mirsky60](LITERATURE.md#mirsky60) and quantum [Pinsker](LITERATURE.md#pinsker). Its additional step uses the unitary-invariant, tensor-multiplicative function $`F_t(\rho)=\mathrm{Tr}\rho^{1+it}`$ to detect a mismatch between the preserved joint spectrum and the spectrum required by reversible erasure. The scalar Lipschitz estimate is supplied in the proof; no operator-Lipschitz theorem is assumed.

The construction uses the established virtual-qubit perspective [BLPS12](LITERATURE.md#blps12) and binomial concentration [Hoeffding63](LITERATURE.md#hoeffding63). The new work is to arrange a complete permutation with a uniform heat bound in the joint small-gap, large-bath limit, and to implement it coherently inside the occupied sectors of the original paired bath.

## Homogeneous baths and finite-bath optimization

### [AHJM11]: the fixed-gap resonance is inherited

Allahverdyan, Hovhannisyan, Janzing, and Mahler analyze a reservoir of identical spins. Section VI.B, Eqs. (90), (93), and (94), gives the asymptotic work at maximal cooling and the special gap ratios at which the Landauer value is attained. Their degenerate-target specialization has no memory energy change, so its work is the bath heat. For a bit, the resonance is $`\ln2/(\beta\Delta)\in\mathbb Z`$. [AHJM11](LITERATURE.md#ahjm11)

That fixed-gap result is not a contribution of this repository. The present converse quantifies how a nonresonant obstruction survives individually vanishing detunings, without imposing maximal cooling at each finite bath size. The matching construction then identifies when those detunings suffice to remove the obstruction in the paired architecture. General fixed $`d`$ and the full two-parameter limit are included in the stated theorem.

### [MMO16]: the finite error–heat optimization is inherited

Mohammady, Mohseni, and Omar optimize over joint unitaries for finite-dimensional erasure. Section 2.4 and Theorem C.1 give the minimum-heat rule conditional on maximal reset probability. Section 2.5 and Theorem C.2 extend the analysis to the error–heat tradeoff through sequential swaps and partial swaps. Thus their result is broader than a maximum-cooling sorter. [MMO16](LITERATURE.md#mmo16)

The critical heat theorem uses the finite sorting rule on the specified paired thermal bath. A within-shell limit gives the smoothed cumulative counts and their rank displacement. A fixed penalty for reset failure translates that count into an all-unitary heat lower bound, including sequences with arbitrary vanishing error. The absolute heat in this joint limit is the additional result.

The [accuracy–heat frontier](../science/accuracy_heat_frontier.md) evaluates the optimum at every fixed channel error in this joint limit. The spectral ordering inherits finite-bath majorization. Near-uniform Weyl averaging controlled by a vanishing fraction of the original bath extends the mixed-input optimum to worst-input heat and reference-sensitive accuracy. The equality condition for partial reset uses the positive finite shell spread. It requires a common integer shell displacement for the target and failure sectors.

## Spectral requirements and controlled cooling

### [T23]: spectral shape and occupied weight already matter

Taranto and coauthors develop energy-gap variety, control complexity, and explicit cooling constructions. Their Appendix D4, Theorem 12, treats maximal cooling of an initially maximally mixed target. For the qubit case with even bath dimension $`D`$, its Eqs. (D23)–(D24) require the upper half of the bath spectrum to carry asymptotically all weight and

```math
\frac{\lambda_{\lfloor i/2\rfloor}
      +\lambda_{D/2+\lfloor i/2\rfloor}}
     {2\lambda_i}\longrightarrow1,
```

with the negligible-weight qualification discussed there. The end of D4 expressly distinguishes arbitrary near-perfect protocols. [T23](LITERATURE.md#t23)

This repository does not claim to discover spectral sensitivity or to refute that analysis. It supplies an explicit stability scale and a converse independent of the finite optimizer. The paired construction also explains why the thermally populated detuning width matters: dense or finely spaced formal gaps alone do not establish attainability for an arbitrary prescribed bath. A useful example is $`\delta_N=\Delta N^{-\alpha}`$ with $`1/2\lt \alpha\lt 1`$: many-body gap spacing shrinks and the total detuning bandwidth grows, while the nonresonant heat floor persists.

### [T25]: optimized collision schedules use different controls

Taranto and coauthors derive finite-resource heat bounds using thermodynamic length. Their Theorem 1 assumes swaps with a fresh qudit machine, with an arbitrary machine Hamiltonian at each step; qubit optimality is developed in Appendix B1. Appendix C studies sorted and rescaled GOE-derived gap schedules. [T25](LITERATURE.md#t25)

Those controls permit engineering a sequence of machine gaps. Here the physical gaps are prescribed near one fixed value, all bath qubits are initially present, and no replacement or rethermalization is supplied during the protocol. The resulting threshold is a property of that restricted bath architecture.

### [LP25]: convergence-rate bounds do not decide attainability of a fixed bath family

Lipka-Bartosik and Perarnau-Llobet prove an inverse-size lower bound on entropy production for noninteracting reservoirs and construct interacting reservoirs with inverse-square convergence. Their framework permits engineering the reservoir Hamiltonian. [LP25](LITERATURE.md#lp25)

An inverse-size lower bound can vanish even for a particular bath family whose actual excess heat stays positive. The present theorem addresses this separate attainability question. It neither improves their optimal convergence rates nor compares interacting and noninteracting architectures.

## Recent finite-resource analyses

| Source | Established result relevant here | Distinction from this theorem |
|---|---|---|
| [X25](LITERATURE.md#x25) | Cooling with nonidentical thermal qubits; energetic criteria, reducibility, and perfect-matching descriptions of cooling operations. Appendix H includes cost optimization; Appendix I2 discusses lifting median degeneracies by small gap noise. | The threshold concerns vanishing error **and** vanishing excess heat for a prescribed shrinking-detuning sequence. It is not a statement about the cardinality of swappable sets or finite circuit optimization. |
| [N26](LITERATURE.md#n26) | Comparison of coarse-grained classical-bit and qubit erasure under finite control, energy, and interaction resources; the explicit model includes a work system and energy-conserving interactions. | The present theorem fixes a finite-dimensional memory and varies the spectral structure of one initially thermal bath under arbitrary joint driving. It makes no classical-versus-quantum implementation comparison. |

## Bounded product baths

The [general criterion](../science/bounded_gaps.md) uses the same equilibrium spectral information as the paired converse. The magnitude of $`\mathrm{Tr}\,\tau_B^{1+it}`$ equals that of the bath energy characteristic function in thermal units. The converse follows from the [entropy balance](LITERATURE.md#rw14), [Pinsker inequality](LITERATURE.md#pinsker) and [ordered spectral variation](LITERATURE.md#mirsky60). A fixed test frequency can miss the effect of a rigidly drifting bath.

The sufficiency argument concerns arbitrary rows of known, uniformly bounded qubit gaps. The proof expresses the distance between ordered spectra through an exponentially smoothed energy count, uses Hölder and Plancherel to control its translation, and bounds the energy cost of rank sorting using one-bit transitions and [concentration](LITERATURE.md#hoeffding63). These steps supply both a criterion in the individual gaps and control of the heat carried by rare configurations.

The sorting rule itself follows [MMO16](LITERATURE.md#mmo16). The necessity result for maximal cooling in [T23](LITERATURE.md#t23) concerns ordered machine eigenvalues. Here the converse allows any rate of approach to reset, and the constructive direction gives one channel for every input. [X25](LITERATURE.md#x25) studies finite nonidentical thermal qubits and the cost of implementing cooling swaps. The present question is which prescribed sequences achieve vanishing excess heat under unrestricted driving. The equal-spin resonance in [AHJM11](LITERATURE.md#ahjm11) is recovered in the bit case.

## Growing memories on a homogeneous bath

[Richens, Alhambra and Masanes](LITERATURE.md#ram17) obtain finite-heat-capacity corrections to work bounds. The square of the entropy displacement divided by twice the dimensionless heat capacity gives the smooth comparison $`9c^2/4`$ here. The [growing-memory proof](../science/growing_memory.md) derives that comparison directly from the maximal entropy at a prescribed bath energy. It does not import an attainability statement from a continuum description or an expansion for a fixed task.

The [identical-spin resonance](LITERATURE.md#ahjm11) is already present for a fixed target. Our claim charges the total heat of resetting $`\lfloor c\sqrt n\rfloor`$ unknown qubits at half-diamond accuracy $`n^{-2}`$ with a prescribed resonant bath. The finite sorting idea is shared with [MMO16](LITERATURE.md#mmo16). The additional step resolves the fractional rank in each shell as both the dimension and bath grow, proves uniform heat control and computes the positive correction left after the smooth heat-capacity term.

## Boundaries of the result

The general criterion fixes memory dimension and positive temperature and assumes noninteracting Gibbs qubits with a uniform upper gap bound. The centered sum rule also requires all gaps to approach one positive value uniformly. The exact heat curve at finite positive collective detuning uses the paired spectrum. Gate complexity, locality requirements, catalysts, extra entropy sinks and interacting reservoirs remain separate questions.

The [source guide](LITERATURE.md) records the source versions and proof dependencies. This comparison covers the stated results and leaves priority beyond the inspected literature open.
