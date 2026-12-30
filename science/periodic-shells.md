# Reset heat for overlapping bands

**With k = ⌊√N⌋ the limiting heat above k ln 2 is 0.53948439… at spacing 2k and zero at spacing k. The smooth expression gives only 0.50224643… at 2k.**

Use N spins of gap ln 2 and an independent register with labels j positive multiples of L below N. Its degeneracy is 2ʲ and its energy is j ln 2 − 12 ln[(j/N)(1−j/N)]. At inverse temperature one a single driven unitary must reset k degenerate qubits to half-diamond error N⁻³. The heat is the worst-input bath energy increase. Combine band and spin counts into shells. On the k scale their multiplicity after removing the exponential factor follows a periodic Gaussian sum of period L/k. Shifting by one changes the local ratio of input to output ranks. Sorting the discrete ranks rounds this log ratio according to the occupied fraction of the shell. The variation of the register envelope splits nominal levels, so cumulative ranks on both sides of the split must be controlled. The error allowance is met even for references since overflow is negligible and each successful bath microstate resets the whole input space. No circuit complexity bound is assumed.

## How to check the transfer

List all memory labels consecutively for one bath microstate. Follow their ranks under energy sorting and compare the rounded output level with a smooth interpolation.

The spin bath supplies the discrete rank law inside a shell and a channel test for worst-case inputs. The engineered register fixes the Gibbs envelope and the band spacing. The [full proof in Landauer-Heat-Capacity-Gap](https://github.com/GoGoKo699/Landauer-Heat-Capacity-Gap/blob/main/science/periodic-shells.md) gives the joint argument.

[Learning guide](../learning/README.md) · [Overview](../README.md)
