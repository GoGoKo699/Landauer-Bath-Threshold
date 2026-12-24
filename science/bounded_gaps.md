# Reversible erasure with arbitrary bounded qubit gaps

[Home](../README.md) · [Model](model.md) · [Paired threshold](theorem.md) · [Finite checks](../verification/README.md#bounded-gap-baths)

A common shift of every qubit gap can move a spectral obstruction without weakening it. Spreading the same amount of variation across the qubits can remove it. The distinction can be read directly from the prescribed gaps, even when they have no common baseline.

## The bath and the criterion

Keep the [operational model](model.md) with fixed $`d\ge2`$, fixed $`0\lt\beta\lt\infty`$ and a single globally driven unitary. Replace the pairs by $`n`$ independent Gibbs qubits. The dimensionless gaps $`x_j=\beta\Delta_j`$ may change in every row as $`n\to\infty`$. Assume only $`0\le x_j\le b`$ for a fixed finite $`b>0`$. Zero gaps and exactly coincident energies are allowed. The complete bath starts in its product Gibbs state, independent of the memory and any inaccessible reference.

Write $`s=\ln d`$ and $`p_j=(1+e^{x_j})^{-1}`$. For a bath string $`z`$, let $`E(z)=\sum_j x_j z_j`$ be its energy in thermal units. Its equilibrium characteristic function is

```math
\phi_n(t)=\mathbb E_{\mathrm G} e^{itE}
=\prod_{j=1}^n(1-p_j+p_j e^{itx_j}).
```

A Fourier component matters only if it changes under a shift by the desired heat $`s`$. Measure the largest such mismatch on each bounded frequency interval by

```math
C_n(K)=\sup_{|t|\le K}
 |1-e^{its}|\,|\phi_n(t)|.
```

**Theorem.** The following conditions are equivalent.

1. Some sequence of allowed unitaries has vanishing target population error on $`I_d/d`$ and $`\beta Q_n(I_d/d)\to s`$.
2. For every fixed finite $`K>0`$, $`C_n(K)\to0`$.
3. A sequence of basis permutations has vanishing half-diamond error from pure replacement and $`\sup_\rho|\beta Q_n(\rho)-s|\to0`$.

Here heat is the mean gain of the entire bath. Condition 3 fixes the limiting cost for each input, including coherent inputs. The maximum-input formulation in [T1](theorem.md#t1-exact-attainability-threshold) is equivalent as well, by the ordinary Landauer bound on the mixed input. Failure of condition 2 can be confined to a subsequence. It need not imply a uniform penalty on all rows.

**Construction.** Sort bath configurations in order of increasing energy, breaking ties by a fixed ordering. List all $`d`$ memory labels consecutively at each bath rank. Send the first $`2^n`$ joint inputs in this list to the same ranks in the reset sector, also in increasing energy. Complete the permutation by any bijection of the remaining inputs and outputs. This uses the [finite rearrangement method](../references/RELATED_WORK.md) without an extra register or a measurement. The theorem gives no efficient gate or time bound for implementing the permutation.

## What changes when all gaps approach one value

Suppose $`\max_j|x_j-x_*|\to0`$ for $`x_*>0`$. Write $`\bar x_n=n^{-1}\sum_jx_j`$.

- If $`s/x_*\in\mathbb Z`$, every such sequence permits reversible erasure.
- Otherwise reversible erasure is possible exactly when

```math
\sum_{j=1}^n(x_j-\bar x_n)^2\longrightarrow\infty.
```

To deduce this from the theorem, use

```math
|\phi_n(t)|^2=\prod_j(1-a_j(t)),\qquad
a_j(t)=4p_j(1-p_j)\sin^2(tx_j/2).
```

If condition 2 fails, along a subsequence there are bounded frequencies $`t_n\to t_*`$ at which both factors in the mismatch are bounded away from zero. In particular $`t_*s\notin2\pi\mathbb Z`$. Since $`p_j(1-p_j)`$ is uniformly positive and $`1-a\le e^{-a}`$, the sum of the squared sines stays bounded. Thus $`t_*x_*=2\pi m`$ for a nonzero integer $`m`$. This is impossible at resonance. Otherwise all the phases approach that same multiple of $`2\pi`$ uniformly, so

```math
t_n^2\sum_j(x_j-\bar x_n)^2
\le\sum_j(t_nx_j-2\pi m)^2=O(1).
```

Conversely, on any subsequence of bounded centered sum, take $`t_n=2\pi/\bar x_n`$. Each $`a_j(t_n)`$ goes uniformly to zero and their sum stays bounded. The product remains bounded below by a positive constant, using $`\ln(1-a)\ge-2a`$ for $`0\le a\le1/2`$. Off resonance, the memory mismatch stays positive in the limit. This proves the claim.

**A moving resonance.** Take a bit, $`x_*=1`$ and even $`n`$. In the first bath all gaps are $`1+n^{-1/4}`$. In the second, half the gaps are $`1+n^{-1/4}`$ and half are $`1-n^{-1/4}`$. Both have $`\sum_j(x_j-1)^2=\sqrt n`$. The centered sums are zero and $`\sqrt n`$, respectively. Only the second bath permits reversible erasure.

In the first bath every fixed nonzero frequency has $`|\phi_n(t)|\to0`$. Away from multiples of $`2\pi`$ each factor stays below one by a fixed amount. At a nonzero multiple the sum of squared sines grows as $`\sqrt n`$. Yet $`|\phi_n(2\pi/\bar x_n)|=1`$ in every row. A pointwise test misses this obstruction.

**Other limits.** The original $`N`$ pairs have $`n=2N`$ and centered sum $`2N(\beta\delta_N)^2`$, recovering T1 off resonance and settling all shrinking detunings at resonance. If instead $`\max_j x_j\to0`$, the condition is $`V_n=\sum_jx_j^2\to\infty`$. Necessity follows below. For sufficiency, on each fixed interval $`|\phi_n(t)|\le e^{-c t^2 V_n}`$ eventually for some $`c>0`$, by the product formula and the small-angle sine bound. Multiply by $`|1-e^{its}|\le s|t|`$.

## Proof of the theorem

### A distance between spectra

Drop the row index. Write $`Z=\sum_z e^{-E(z)}`$, and let $`B(u)`$ count configurations of energy at most $`u`$. Define

```math
G(u)=e^{-u}B(u)/Z.
```

This is the density of a Gibbs-distributed energy plus an independent rate-one exponential variable. Each string contributes $`e^{-E(z)}/Z`$ times the exponential density shifted by $`E(z)`$. This smoothing is a mathematical identity and costs no physical randomness.

Let $`D_*`$ be the sum of absolute differences between the decreasing eigenvalue lists of $`I_d/d\otimes\tau_B`$ and $`|0\rangle\langle0|\otimes\tau_B`$, keeping all zeros. Exactly

```math
D_*=\int_{\mathbb R}|G(u)-G(u-s)|\,du.
```

Indeed, integrate the count of disagreements above a common positive threshold over all thresholds. Each sorted list above threshold is a prefix, so the disagreement count is the absolute difference in their lengths. At threshold $`e^{-u}/Z`$ these lengths are $`dB(u-s)`$ and $`B(u)`$ up to endpoint conventions. Changing variables supplies the factor $`e^{-u}/Z`$. No continuity of the cumulative count is needed.

Under condition 1 the memory output approaches the target in trace norm and its entropy vanishes. For example the target population $`1-\epsilon`$ gives trace norm error at most $`2\sqrt\epsilon`$ by pure-state decomposition, convexity and concavity of the square root. The [exact entropy balance and Pinsker inequality](spectral_obstruction.md#1-the-exact-entropy-balance) put the joint output arbitrarily close to the product of its memory marginal with the initial Gibbs state. By unitary invariance and [ordered eigenvalue variation](../references/LITERATURE.md#mirsky60), $`D_*\to0`$. With positive-sign Fourier convention,

```math
\widehat G(t)=\frac{\phi(t)}{1-it},\qquad
C_n(K)\le\sqrt{1+K^2}\,D_*.
```

The inequality follows by taking the transform of the density difference. This proves condition 2 without restricting the error decay rate.

### From compact frequency intervals to the full distance

Assume condition 2. First $`V=\sum_j x_j^2\to\infty`$. Otherwise choose small fixed $`t`$ with $`|t|b\le1`$ and $`ts\notin2\pi\mathbb Z`$. Since $`a_j(t)\le t^2x_j^2/4`$, the product formula bounds $`|\phi(t)|`$ away from zero on a bounded-$`V`$ subsequence, a contradiction.

On any interval $`I`$ of length one there is a constant depending only on $`b`$ such that

```math
\int_I|\phi(t)|\,dt\le A_b/\sqrt V.
```

To prove it, omit zero gaps, whose factors are one. For each remaining factor $`f_j(t)=1-p_j+p_j e^{itx_j}`$, the product formula yields

```math
|f_j(t)|\le \exp[-c_b\sin^2(tx_j/2)]
```

with $`c_b>0`$. Split $`I`$ at midpoints between consecutive zeros of the sine. The number of pieces is bounded in terms of $`b`$. On each piece the nearest zero $`t_0`$ satisfies $`|\sin(tx_j/2)|\ge x_j|t-t_0|/\pi`$. Thus $`|f_j|^{V/x_j^2}`$ is bounded by a Gaussian of width proportional to $`1/\sqrt V`$ around that zero. Its integral over $`I`$ is at most $`A_b/\sqrt V`$. Hölder's inequality with reciprocal exponents $`x_j^2/V`$ proves the displayed estimate, also when there is only one positive gap.

Put $`H=G-G(\cdot-s)`$. Both densities are bounded by one and integrable. Plancherel gives

```math
2\pi\sqrt V\,\Vert H\Vert_2^2
=\sqrt V\int_{\mathbb R}
\frac{|1-e^{its}|^2|\phi(t)|^2}{1+t^2}\,dt.
```

For fixed integer $`K\ge1`$ the numerator on $`[-K,K]`$ is at most $`2C_n(K)|\phi(t)|`$. The unit-interval estimate makes this part tend to zero even with the prefactor. Outside this interval bound the numerator by $`4|\phi(t)|`$. Summing the same estimate over unit intervals gives a tail bounded by $`O_b(1/K)`$. Sending $`K`$ to infinity after the row limit proves $`\sqrt V\,\Vert H\Vert_2^2\to0`$.

The two densities have variance at most $`1+V/4`$ and means separated by $`s`$. On a window of radius $`M\sqrt V`$ around the first mean, the integral of $`|H|`$ is at most $`(2M\sqrt V)^{1/2}\Vert H\Vert_2`$, which vanishes for fixed $`M`$. Chebyshev bounds the remaining mass in the limit by $`O(M^{-2})`$. Letting $`M`$ grow gives $`D_*\to0`$.

### Enough nearby ranks for every typical input

Spectral closeness alone does not control mean heat when the bath energy range grows. We first prove a uniform displacement bound where the Gibbs mass concentrates. The mean under uniform counting is $`m=\sum_j x_j/2`$. The Gibbs mean satisfies

```math
m-\mathbb E_{\mathrm G}E
=\frac12\sum_j x_j\tanh(x_j/2)\ge a_b V
```

for a constant $`a_b>0`$, since $`\tanh(x/2)/(2x)`$ extends continuously at zero with value $`1/4`$. Choose $`0\lt c\lt a_b/2`$. A string is typical if its energy $`u`$ satisfies $`u\le m-2cV`$. By [Hoeffding's inequality](../references/LITERATURE.md#hoeffding63), atypical Gibbs mass is at most $`e^{-2(a_b-2c)^2 V}`$.

On the bit cube, give each edge in direction $`j`$ weight $`x_j`$. The total weight of edges leaving the sublevel of energy $`v`$ is

```math
J(v)=\sum_{E(z)\le v}2(m-E(z)).
```

Indeed each string contributes the signed weights $`x_j(1-2z_j)`$. Edges internal to the sublevel cancel in pairs. An exiting edge flips a zero to one and contributes positively.

Fix $`L>d/(2c)`$. For a typical $`u`$ and sufficiently large $`V`$, $`u+L\le m-cV`$. It follows that

```math
2cVL B(u)\le\int_u^{u+L}J(v)\,dv
\le V B(u+L+b).
```

The lower bound counts just the strings of energy at most $`u`$ and uses positivity throughout. For the upper bound, each edge crosses the moving boundary for length at most $`x_j`$. Charge at most $`x_j^2`$ to its upper endpoint, whose energy is at most $`u+L+b`$. Each endpoint has at most one such edge per coordinate. Summation gives the claimed upper bound.

Thus $`B(u+L+b)\ge dB(u)`$. For a typical string at rank $`r`$, the destination of label $`1\le\ell\le d`$ is the reset sector at bath rank $`d(r-1)+\ell`$. This rank is at least $`r`$ and at most $`d B(u)`$. Its energy displacement $`h`$ lies in $`[0,L+b]`$ even at degeneracies. The corresponding term in $`D_*`$ is

```math
\frac{e^{-u}}{d Z}\,|1-e^{s-h}|.
```

On this compact interval $`|h-s|\le e^{L+b}|1-e^{s-h}|`$ by the mean value theorem. Summing shows that the expected absolute error in displacement on typical strings, with Gibbs weights and uniform labels, tends to zero.

### Controlling rare energies even with small gaps

When the gap list includes many tiny entries, $`\sum_j x_j`$ can grow much faster than $`V`$. Instead of using the full range, compare the joint input law $`P`$ of uniform memory labels and Gibbs strings with the uniform joint law $`U`$. Their density ratio $`R=P/U`$ satisfies

```math
\mathbb E_U R^2
=\prod_j[1+\tanh^2(x_j/2)]\le e^{V/4}.
```

This follows by evaluating each squared Bernoulli density ratio against a fair bit. Under $`U`$, the energy $`Y`$ either before or after any basis permutation has the same uniform-counting law. Hoeffding followed by Cauchy–Schwarz therefore gives

```math
P(|Y-m|>r)
\le\min\{1,\sqrt2\,e^{V/8-r^2/V}\}.
```

Integrate in $`r^2`$, splitting at $`V^2`$, to get $`\mathbb E_P(Y-m)^2=O(V^2)`$ for $`V\ge1`$. The same order bounds the second moment of the difference $`h`$ of the two energies. Cauchy–Schwarz against the atypical indicator now gives a vanishing contribution to $`\mathbb E_P|h-s|`$, for any completion of the permutation.

Together the bounds give $`\mathbb E_P|h-s|\to0`$. For each fixed memory label the conditional mean absolute error is at most $`d`$ times this quantity. The pulled-back bath Hamiltonian is diagonal, so heat on an arbitrary input is a convex combination of the label heats. This proves uniform convergence.

Finally each typical bath string sends the entire memory basis to the target tensored with orthogonal bath states. It implements the pure replacement channel even on a reference-entangled input. The bath starts diagonal, so the half-diamond error is at most the total atypical Gibbs probability. This proves condition 3. Applying it to the mixed input gives condition 1 and closes the equivalence.

The [comparison with earlier work](../references/RELATED_WORK.md#bounded-product-baths) separates the asymptotic criterion from finite sorting and homogeneous resonance. Exact heat away from reversibility for general rows remains open here. The [critical heat curve](critical_heat.md) and [fixed-error frontier](accuracy_heat_frontier.md) use the extra structure of paired gaps.
