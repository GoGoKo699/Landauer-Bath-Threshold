# A resonant bath and a growing memory

[Home](../README.md) · [Fixed-memory model](model.md) · [Prior work](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md)

With $`\beta\Delta=\ln2`$, one bath excitation has precisely the energy required to erase one bit at the Landauer limit. The [bounded-gap theorem](bounded_gaps.md) permits reversible erasure of any **fixed** number of qubits in this bath. Now let the number grow on the scale of the bath's thermal fluctuations. Even though the translation remains an integer number of gaps, the exact heat exceeds the smooth heat-capacity prediction.

## The result

Use $`n`$ identical, independent Gibbs qubits of gap $`\Delta`$ and a memory of $`m=\lfloor c\sqrt n\rfloor`$ qubits, with $`c>0`$ fixed. Put $`a=\beta\Delta=\ln2`$ and $`d=2^m`$. The bath excitation probability is $`1/3`$. The memory Hamiltonian is zero at the boundaries. As in the [model](model.md), allow one externally driven unitary on memory and bath, with no additional apparatus. Reset to the all-zero memory state, with half-diamond distance at most $`n^{-2}`$ from the replacement channel. The input may be entangled with an untouched reference.

Let $`Q_n^*`$ be the infimum over such unitaries of the maximum heat over memory inputs, measured by the energy gained by the complete bath. For a standard normal variable $`Z`$ define

```math
V=\frac{9c^2/4+(3c/\sqrt2)Z}{a},\qquad
f(y)=\lfloor y\rfloor+2-2^{1-\{y\}},
```

where $`\{y\}=y-\lfloor y\rfloor`$, including for negative arguments. Then

```math
\boxed{\displaystyle
\lim_{n\to\infty}\big(\beta Q_n^*-m\ln2\big)
=a\,\mathbb E f(V)>\frac{9c^2}{4}.}
```

The subtraction uses the actual integer $`m`$. Replacing it by $`c\sqrt n`$ could introduce another bounded oscillation. The construction has exponentially small reset error and attains the heat limit uniformly in the input.

| $`c`$ | Smooth excess | Exact limiting excess, rounded |
|---:|---:|---:|
| 0.25 | 0.140625 | 0.180346 |
| 0.5 | 0.562500 | 0.602221 |
| 1 | 2.250000 | 2.289721 |

Both excesses are in thermal units. [Calculation](../scripts/check_growing_memory.py)

## Why the smooth prediction is smaller

The bath heat capacity in units of $`k_{\mathrm B}`$ is $`2na^2/9`$. If the final bath could simply move along its equilibrium curve and absorb $`ma`$ nats of entropy, the quadratic heat correction would be $`(ma)^2/(2\cdot 2na^2/9)\to9c^2/4`$.

One can derive this benchmark within the present model. For a maximally mixed memory, unitarity and subadditivity require the final bath entropy to rise by at least $`ma-o(1)`$, since the output memory entropy is at most $`h(n^{-2})+n^{-2}\ln(d-1)=o(1)`$. Here $`h`$ is binary entropy in nats. At mean excitation increase $`s`$, the bath entropy is at most $`n h(1/3+s/n)`$ by local dephasing, subadditivity and concavity. Around $`s=m+O(1)`$ the possible increase is at most

```math
as-\frac{9s^2}{4n}+O(|s|^3/n^2).
```

Solving the increasing branch yields the smooth lower bound. The missing term comes from sorting on discrete shells. At $`y=k+t`$, $`0\le t\lt1`$, the excess of $`f(y)`$ over $`y`$ is $`2-2^{1-t}-t`$. This strictly concave function vanishes at both endpoints of the unit interval. It is positive in between. As $`V`$ has a continuous density for every $`c>0`$, the strict inequality follows once the limit is proved.

## A finite comparison valid for every unitary

Write $`C_k=\binom nk`$, $`S_k=\sum_{i=0}^k C_i`$, and $`S_{-1}=0`$. Order bath strings by increasing excitation, breaking ties once. For each string list its $`d`$ memory labels consecutively. On the maximally mixed input the corresponding joint eigenvalues decrease in this order. Draw rank $`R`$ from this eigenvalue list with probability equal to its eigenvalue. The input excitation $`K`$ is binomial with parameters $`n,1/3`$. Conditional on $`K=k`$, $`R`$ is uniform on the integers from $`dS_{k-1}+1`$ to $`dS_k`$.

Define $`L`$ to be the first $`l`$ with $`S_l\ge R`$, assigning $`L=n`$ on overflow. This last assignment is a convention for the comparison, with no implied physical output. For $`0\le l\lt n`$ the subspace with reset memory and at most $`l`$ output excitations has dimension $`S_l`$. Under any unitary its probability is bounded by the sum of the largest $`S_l`$ joint eigenvalues, namely $`\Pr(L\le l)`$. To see this, expand the projector in the rotated eigenbasis. Its diagonal entries lie in the unit interval and sum to its rank.

The probability of failing the reset test is at most the channel error $`\epsilon`$. Therefore $`\Pr(K_{\rm out}\le l)\le\Pr(L\le l)+\epsilon`$. Summing the complementary probabilities gives

```math
\beta Q_n^*\ge a\,\mathbb E(L-K)-an\,n^{-2}.
```

Taking the maximally mixed input for this lower bound is legitimate because the objective is worst-input heat. The lower bound does not assume a permutation or incoherent evolution.

## One permutation matches the comparison

For all large $`n`$ we have $`m\le n`$. Map ranks $`1,\ldots,2^n`$ to the reset subspace in increasing bath order. Complete the bijection arbitrarily into the orthogonal complement. This is the spectral sorter used for the fixed-memory problem.

Because $`d`$ divides $`2^n`$, each of the first $`2^{n-m}`$ bath strings resets the **entire** memory input space. For fixed such string, the different memory labels go to distinct bath states with identical reset memory. Tracing out the bath realizes the replacement channel even for a reference-entangled input. The remaining bath strings have total probability $`p_{\rm tail}`$ independent of the input. The channel is a convex mixture with half-diamond error at most $`p_{\rm tail}`$.

Choose a constant $`1/3\lt b\lt1/2`$. Since $`h(b)\lt\ln2`$, the count $`S_{\lfloor bn\rfloor}\le e^{nh(b)}`$ is eventually below $`2^{n-m}`$. The omitted Gibbs probability is therefore exponentially small by binomial concentration. This is stronger than the required $`n^{-2}`$.

For each successful bath string, the assigned excitation numbers form a consecutive segment of a nondecreasing list ranging from zero to $`n`$. The sum of their within-segment ranges over all successful strings is at most $`n`$. Each string has weight at most $`(2/3)^n`$. Thus the expected output excitation for any input differs from $`\mathbb E L`$ by at most

```math
n(2/3)^n+n p_{\rm tail}.
```

Off-diagonal memory entries contribute zero because the unitary permutes the basis and the measured energy is diagonal. The overflow term allows any completion. Together the bounds reduce the entire optimization to the limit of $`\mathbb E(L-K-m)`$.

## Where a rank lands

Write $`x=(k-n/3)/\sqrt n`$. For bounded $`x`$ and each fixed integer $`s`$, the ratio of shell sizes obeys

```math
\ln\frac{C_{k+m+s}}{C_k}
=(m+s)a-\frac92 cx-\frac94 c^2+o(1).
```

Indeed, summing $`\ln[(n-k-i+1)/(k+i)]`$ over $`1\le i\le m+s`$ gives the constant $`a`$ per step and first correction $`-\tfrac92(x/\sqrt n+i/n)`$. The summed remainder is $`O((1+x^2)/\sqrt n)`$ on bounded windows. The floor in $`m`$ affects the linear term exactly and the others by $`o(1)`$.

Throughout this window, $`S_{k-1}/C_k\to1`$ and $`S_{k+m+s}/C_{k+m+s}\to2`$. Each ratio follows by writing a backward geometric sum whose successive factors converge to $`1/2`$ and are bounded above by a constant strictly below one. These estimates are uniform on compact $`x`$ intervals.

Use an independent $`U`$ uniform on $`(0,1)`$ to generate the conditional rank as $`R=d S_{k-1}+\lceil U d C_k\rceil`$. Dividing both the rank and its destination cutoff by $`d C_k`$ gives

```math
\frac{R}{d C_k}=1+U+o(1),\qquad
\frac{S_{k+m+s}}{d C_k}
=2\exp\!\left(as-\tfrac92 cx-\tfrac94c^2\right)+o(1).
```

By the binomial central limit theorem, $`x`$ converges in law to $`(\sqrt2/3)Z`$. Comparing the two expressions for every integer $`s`$ yields

```math
L-K-m\ \Longrightarrow\
\left\lceil V+\log_2\frac{1+U}{2}\right\rceil .
```

Here $`Z`$ and $`U`$ are independent. Each limiting cutoff has zero probability of equality by continuity of $`U`$. The compact-window calculation extends to the full distribution by tightness of $`x`$.

## Control of the average

An integer displacement of order $`n`$ outside a bounded window could invalidate the heat limit. We give a uniform tail bound. For $`|x|\le\sqrt{3\ln n}`$ the same expansion with $`s=0`$ has remainder $`O_c((1+x^2)/\sqrt n)`$. The backward sums and $`R/(d C_k)`$ are bounded above and below by positive constants uniformly there. Hence

```math
|\ln(S_{k+m}/R)|\le A_c(1+|x|).
```

For shell indices within $`O_c(\sqrt{n\ln n})`$ of $`n/3`$, the ratios $`S_{l+1}/S_l`$ converge uniformly to two by the same geometric argument. They are at least $`3/2`$ for large $`n`$. Moving at most $`1+\lceil A_c(1+|x|)/\ln(3/2)\rceil`$ shells in either direction thus brackets the rank. The displacement is bounded by a constant times $`1+|x|`$ in this window, whose tails are uniformly integrable by the bounded second moment of $`x`$.

Outside it, Hoeffding's inequality gives probability at most $`2n^{-6}`$, and the absolute displacement is at most $`n+m`$. Thus the means converge as well. Conditional on $`V=k+t`$ with $`k`$ integer and $`0\le t\lt1`$, the limiting ceiling is $`k+1`$ with probability $`2-2^{1-t}`$ and $`k`$ otherwise. Its mean is exactly $`f(V)`$, completing the proof.

The total excess stays positive at fixed $`c>0`$ even though the excess **per bit** vanishes. This is compatible with the earlier fixed-memory resonance and shows precisely where its fixed-dimension assumption matters.
