# Learning the collective Landauer threshold

[Home](../README.md) · [Source-to-project bridge](ANCHOR_BRIDGE.md) · [30 milestones](MILESTONES.md) · [Scientific account](../science/README.md)

Erasing a memory means returning it to one prescribed state whatever information it initially held. A unitary on the memory and its environment preserves the joint information, so the bath must receive what the memory loses. The familiar Landauer heat describes the reversible limit. This project asks whether a particular sequence of microscopic baths can reach that limit.

The general result allows independent thermal qubits with any uniformly bounded gaps. The paired model adds a simple microscopic way to implement reset. The learning route explains why the scale $`\sqrt N\,\delta_N`$ controls reversible erasure. At finite positive collective detuning, it also shows how to calculate the least heat and why sorting the full bath spectrum attains it.

## One educational anchor

**Sai Vinjanampathy and Janet Anders, _Quantum Thermodynamics_.** *Contemporary Physics* **57**(4), 545–579 (2016). Use the [author version arXiv:1508.06099v2](https://arxiv.org/abs/1508.06099v2), dated 10 May 2016, for the section and page numbers in this route. The [publisher DOI](https://doi.org/10.1080/00107514.2016.1201896) identifies the journal article.

The focused source route uses §2.1 on heat, work, and entropy; §§2.3–2.4 on erasure and side information; and §4.1 on quantum maps and relative entropy. Read these alongside the bridge and the project's examples. The route does not require reading the entire review before approaching the result.

The review supplies the thermodynamic setting. The project supplies the prescribed bath, the spectral witness and its complete frequency test, the small-gap compression construction, and the exact heat curve at finite positive collective detuning. The [source bridge](ANCHOR_BRIDGE.md) connects the review to these results. The [source guide](../references/LITERATURE.md) records the research and mathematical dependencies.

## How the 30 milestones form one story

The [map](MILESTONES.md) defines the project's understanding targets and their dependencies for any reader. It has two phases:

| Phase | Milestones | Role in the story |
|---|---|---|
| [Background and preliminaries](MILESTONES.md#background-preliminaries) | M01–M14 | Connect states, Gibbs qubits, heat and control, entropy, channel accuracy, spectra, and concentration into the complete prescribed-bath task. |
| [Narrative and innovation](MILESTONES.md#narrative-innovation) | M15–M30 | Follow the paired construction, extend the criterion to arbitrary bounded gaps, then compare a growing resonant memory with fixed-memory heat at each allowed reset error. |

The background ends with one operational model. The narrative connects the original threshold proof to the sharper spectral count at finite positive detuning. Each milestone has a central question, an understanding target, dependencies, a conceptual connection, and source pointers.

## Reading routes

| Starting question | Route |
|---|---|
| How does ordinary erasure lead to this bath question? | [Source bridge](ANCHOR_BRIDGE.md), then [M01–M14](MILESTONES.md#background-preliminaries). |
| Why can a large bath retain a positive heat penalty? | [M15–M19](MILESTONES.md#m15), then the [spectral obstruction](../science/spectral_obstruction.md). |
| How can one unitary reset every memory input at bounded heat? | [M20–M24](MILESTONES.md#m20), then the [compression proof](../science/compression.md). |
| Where do the useful small-gap qubits come from? | [M25–M27](MILESTONES.md#m25), then the [paired-bath realization](../science/paired_bath.md). |
| When does diverging detuning reach the Landauer heat? | [M28](MILESTONES.md#m28), the [threshold theorem](../science/theorem.md), and the [physical interpretation](../science/interpretation.md). |
| How can equal deviations from a nominal gap give opposite answers? | [M28](MILESTONES.md#m28), [shared drift and variation](ANCHOR_BRIDGE.md#shared-drift), then the [general gap proof](../science/bounded_gaps.md). |
| What is the exact minimum heat at finite positive detuning? | [M29–M30](MILESTONES.md#m29), the [worked example](ANCHOR_BRIDGE.md#critical-heat-example), and the [critical heat curve](../science/critical_heat.md#the-exact-heat-curve). |
| Why does resonance leave excess heat when the memory grows? | [M29](MILESTONES.md#m29), [growing-memory example](ANCHOR_BRIDGE.md#growing-memory-example), then [the rank calculation](../science/growing_memory.md). |
| When can partial reset be reversible? | [M30](MILESTONES.md#m30), the [partial-reset example](ANCHOR_BRIDGE.md#10-trade-heat-for-a-prescribed-reset-error), and the [saturation proof](../science/accuracy_heat_frontier.md#when-the-entropy-decrease-heat-is-attainable). |
| What do the figures and finite examples verify? | [Verification guide](../verification/README.md), [data contracts](../results/README.md), and [claim map](../verification/CLAIMS.md). |

## Conventions to carry through the route

In the general result $`n`$ counts qubits. For the paired results $`N`$ counts pairs, so the bath has $`2N`$ physical qubits. The memory dimension $`d`$, inverse temperature $`\beta`$, and baseline gap $`\Delta`$ stay fixed. Heat is energy gained by the complete bath. Entropies use natural logarithms, and full-channel error is half the diamond distance to the pure replacement channel.

Global driving is allowed, and the specified bath receives the erased information. When $`c_N=N(\delta_N/\Delta)^2\to c`$ with $`0\lt c\lt\infty`$, the exact limiting heat equals the Landauer value precisely at the arithmetic resonances $`\ln d/(\beta\Delta)\in\mathbb Z`$. At divergence, the original construction reaches the Landauer value for all fixed parameters in the [model](../science/model.md). The [threshold theorem](../science/theorem.md) and [critical heat proof](../science/critical_heat.md) give the relevant limits and error guarantees.

## Reset heat for overlapping bands

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§3.3 and 4.3 alongside the existing milestones. List all memory labels consecutively for one bath microstate. Follow their ranks under energy sorting and compare the rounded output level with a smooth interpolation.

[Work through the argument](../science/periodic-shells.md).
