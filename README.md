# A Collective Threshold for Landauer Erasure

**How much variation between thermal bath qubits is needed to erase a memory reversibly?**

Two thermal baths can have the same total squared deviation from a nominal gap and opposite erasure limits. A common drift moves all gaps together. A spread among the qubits can make room for the memory's information at the Landauer cost.

## Which variations permit reversible erasure?

Fix a $`d`$-level memory and inverse temperature $`\beta=1/(k_{\mathrm B}T)>0`$. The only apparatus is the memory and a prescribed bath of independent Gibbs qubits. One externally driven joint unitary must reset the memory. Heat is the energy gained by the complete bath.

Suppose the $`n`$ qubit gaps in thermal units $`x_j=\beta\Delta_j`$ approach the same positive value $`x_*`$ uniformly. Let $`\bar x_n`$ be their mean. Away from the resonances $`\ln d/x_*\in\mathbb Z`$, erasure with vanishing error and heat approaching $`k_{\mathrm B}T\ln d`$ is possible **exactly when**

```math
\boxed{\sum_{j=1}^n (x_j-\bar x_n)^2\longrightarrow\infty.}
```

At resonance every such sequence works for a fixed memory. For a bit with $`x_*=1`$, shifting every gap up by $`n^{-1/4}`$ leaves a heat penalty. Shifting half up and half down by the same amount permits reversible erasure.

The [general theorem](science/bounded_gaps.md) covers arbitrary uniformly bounded nonnegative gaps, including zero gaps and baths without a common baseline. It tests which Fourier components of the thermally occupied energy distribution survive on bounded frequency intervals. A surviving component must be unchanged by the shift $`\ln d`$. Its frequency can move with bath size.

**How to implement the reset.** Sort the bath by energy. For each bath state list every memory label consecutively. Map the first $`2^n`$ entries into the reset sector in bath energy order, then complete the permutation. Whenever the test passes, this one channel erases even reference-entangled inputs with vanishing half-diamond error, and its heat converges uniformly over inputs. Necessity already holds for the maximally mixed input under any allowed joint unitary.

## What changes when the memory grows?

At $`\beta\Delta=\ln2`$ every fixed number of memory qubits is resonant. For $`m=\lfloor c\sqrt n\rfloor`$ memory qubits and $`n`$ identical thermal qubits, the resonance survives but the total excess heat no longer vanishes. With half-diamond reset error at most $`n^{-2}`$, the minimum worst-input heat has an [exact Gaussian average over discrete shells](science/growing_memory.md). Its excess over $`m\ln2`$ in thermal units strictly exceeds the heat-capacity value $`9c^2/4`$ for every fixed $`c>0`$.

For example, when $`c=1`$ the limiting excess is **2.289721**, above the smooth prediction of **2.25**. Sorting the enlarged memory into a given bath shell sometimes requires moving part of it one shell farther. The fractional position within the shell determines the remaining penalty.

## The paired threshold

Take $`N`$ pairs with physical gaps $`\Delta+\delta_N`$ and $`\Delta-\delta_N`$, fixed $`\Delta>0`$ and $`\delta_N\to0`$. Here $`n=2N`$, the centered sum is $`2N(\beta\delta_N)^2`$, and the nonresonant criterion reduces to

```math
N\left(\frac{\delta_N}{\Delta}\right)^2\longrightarrow\infty.
```

This architecture also permits an explicit construction using the two one-excitation states of each pair and a sharper calculation of the heat at finite positive collective detuning.

| Local variation | Collective behavior | Consequence at nonresonance |
|---|---|---|
| $`\delta_N/\Delta\gg N^{-1/2}`$, with $`\delta_N\to0`$ | Accumulated squared detuning diverges | A complete reset channel reaches the Landauer heat in the limit. |
| $`\delta_N/\Delta\sim aN^{-1/2}`$, fixed $`a>0`$ | Finite collective detuning | A strictly positive excess heat persists. |
| $`\delta_N/\Delta\ll N^{-1/2}`$ | Accumulated squared detuning vanishes | A strictly positive excess heat persists. |

The [theorem](science/theorem.md) gives the exact quantifiers. Its nonresonant converse applies to every allowed unitary, including coherent operations and protocols whose reset error vanishes arbitrarily slowly. Its construction resets arbitrary memory inputs, including reference-entangled inputs, and has a uniform heat upper bound. Above the threshold the limiting maximum-input heat is $`k_{\mathrm B}T\ln d`$.

## Exact heat at the threshold scale

When $`c_N=N(\delta_N/\Delta)^2`$ converges to a finite positive $`c`$, the [critical heat theorem](science/critical_heat.md) gives the exact minimum asymptotic heat. The calculation uses the cumulative number of bath states across neighboring excitation shells. It predicts which higher-energy states must receive the joint Gibbs weights to make room for every memory label in the reset sector.

A spectral-sorting unitary attains the optimum uniformly over memory inputs, including half-diamond reset accuracy. A fixed energy penalty for reset failure gives a matching lower bound for every joint unitary with vanishing error. Off resonance the excess over Landauer heat is positive for every finite positive $`c`$ and decreases as $`c`$ grows. At resonance, the energy shift is an integer number of baseline gaps and the excess vanishes.

For a one-bit memory with $`\beta\Delta=1`$ and $`c=0.05`$, the minimum is about $`0.72314\,k_{\mathrm B}T`$. The Landauer value is about $`0.69315\,k_{\mathrm B}T`$. [Formula, proof and finite calculation](science/critical_heat.md)

## Exact heat at a prescribed error

At the same finite positive $`c`$, the [accuracy–heat frontier](science/accuracy_heat_frontier.md) gives the minimum asymptotic heat for each allowed half-diamond reset error $`\varepsilon`$. For an interior error, sort the bath energies after adding a penalty $`\lambda\Delta`$ to output states outside the reset sector. The derivative of the limiting penalized cost fixes $`\varepsilon`$. A Weyl average controlled by a vanishing fraction of the original bath pairs makes the sorted protocol work uniformly on unknown inputs, including inputs entangled with a reference. The controlling pairs exchange zero heat.

The optimal heat equals the entropy-decrease bound at discrete error targets. For a bit at $`\beta\Delta=\ln((1+\sqrt5)/2)`$, an error of about $`0.190983`$ attains that bound at heat $`0.205502\,k_{\mathrm B}T`$, although full reset at the same temperature and collective detuning has positive excess heat. [Frontier and resonance proof](science/accuracy_heat_frontier.md#when-the-entropy-decrease-heat-is-attainable)

## How the paired construction works

**A spectral obstruction.** The unitary-invariant quantity $`\mathrm{Tr}\rho^{1+it}`$ detects residual spectral structure weighted by Gibbs probability. Combined with the exact Landauer identity and a dimension-independent continuity bound, it gives an explicit finite lower bound on excess heat. At nonresonance, bounded total squared detuning leaves a nonzero obstruction.

**A matching compression.** Each pair's one-excitation sector is a virtual thermal qubit with gap $`2\delta_N`$. A positive fraction of the pairs occupy these sectors. A single block-diagonal permutation uses them to reset the memory. Its overflow completion moves displaced states to lower bath energy, controlling heat even on the small tail that is not reset.

The [fixed-gap maximal-cooling asymptote and its resonances](references/RELATED_WORK.md), and thermal spectral rearrangement methods, are established prior work. The results here turn spectral matching into a necessary and sufficient gap test, then quantify the cost of a mismatch for the paired bath.

## Dense energy differences can still be insufficient

For $`\delta_N=\Delta N^{-\alpha}`$ with $`1/2\lt\alpha\lt1`$, the spacing of available bath energy differences vanishes and their range diverges. Yet the excess heat remains positive off resonance. The distinction is between possible transitions and the thermally occupied spectral structure needed for reversible erasure. See the [physical interpretation](science/interpretation.md).

## Read the science

Start with the [scientific route](science/README.md) or go directly to the [model](science/model.md) and [exact statements](science/theorem.md).

| Question | Authoritative account |
|---|---|
| What apparatus and heat objective are allowed? | [Model and conventions](science/model.md) |
| Which independent qubit baths permit reversible erasure? | [Bounded gaps, moving resonances and complete proof](science/bounded_gaps.md) |
| What happens for a resonant memory growing as the square root of bath size? | [Exact limiting excess](science/growing_memory.md) |
| How does the paired threshold follow? | [Threshold theorem](science/theorem.md) |
| What is the exact optimal heat at finite positive collective detuning? | [Critical heat theorem](science/critical_heat.md) |
| How much heat is needed at an allowed channel error? | [Accuracy–heat frontier](science/accuracy_heat_frontier.md) |
| Why does the obstruction cover every unitary? | [Spectral obstruction](science/spectral_obstruction.md) |
| How is the permutation completed, and why is its heat bounded? | [Small-gap compression](science/compression.md) |
| How does the physical bath supply the virtual qubits? | [Paired-bath construction](science/paired_bath.md) |
| Why does spectral density alone not suffice? | [Physical interpretation](science/interpretation.md) |
| Which ingredients are inherited? | [Related work](references/RELATED_WORK.md) and [source register](references/LITERATURE.md) |
| What can be reproduced numerically? | [Verification](verification/README.md) and [claim map](verification/CLAIMS.md) |

The [LLM reading guide](llms.txt) maps questions to these authoritative files.

## Learning route

The educational anchor is **Sai Vinjanampathy and Janet Anders, _Quantum Thermodynamics_ (2016)**, using [arXiv:1508.06099v2](https://arxiv.org/abs/1508.06099v2). Selected sections introduce heat, work, erasure, side information, and quantum maps.

Start with the [learning guide](learning/README.md). The [source-to-project bridge](learning/ANCHOR_BRIDGE.md) translates the review's conventions and develops the steps needed for this particular bath. The [30-milestone map](learning/MILESTONES.md) contains 14 background milestones and 16 following the contribution, covering spectral obstructions, complete compression, the general gap criterion, growing memories and the paired heat cost at prescribed error. Exact statements and specialist proofs remain in `science/`.

## Reproduce the finite checks

From the repository root, with Python 3.11 or later:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/run_checks.py
python scripts/check_critical_heat.py
python scripts/check_accuracy_heat.py
python scripts/check_growing_memory.py
```

On Windows, activate with `.venv\Scripts\Activate.ps1`. The [verification guide](verification/README.md) explains the finite-unitary checks, optimization comparisons, exact permutation tests, binomial certificates, generated figures and committed reference outputs. The general theorem is established by the analytical proofs.

## Scope

The general criterion assumes a product bath of qubits with uniformly bounded gaps, fixed positive temperature and fixed memory dimension. The centered sum rule uses uniform convergence to a common positive gap. The paired heat and error curves use finite positive collective detuning. The growing-memory result uses a homogeneous bath at one resonant gap and a specified vanishing error tolerance.

Predetermined global driving is allowed. There is no additional entropy sink, catalyst, refreshed reservoir or measurement record. Circuit complexity, locality and operation time are separate resources. The finite-bath certificates apply at their stated nonasymptotic parameters.

## Reset heat for overlapping bands

With k = ⌊√N⌋ the limiting heat above k ln 2 is 0.53948439… at spacing 2k and zero at spacing k. The smooth expression gives only 0.50224643… at 2k.

The spin bath supplies the discrete rank law inside a shell and a channel test for worst-case inputs. See also [Landauer-Heat-Capacity-Gap](https://github.com/GoGoKo699/Landauer-Heat-Capacity-Gap). The engineered register fixes the Gibbs envelope and the band spacing.

[Result and argument](science/periodic-shells.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

The repository retains its [MIT License](LICENSE), copyright 2026 Ruge Lin. See [citation metadata](CITATION.cff) and the [source and assistance record](provenance/README.md).
