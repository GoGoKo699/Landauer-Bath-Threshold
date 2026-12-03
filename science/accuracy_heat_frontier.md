# Heat at a prescribed reset error

[Scientific account](README.md) · [Model](model.md) · [Critical heat](critical_heat.md) · [Reproduce the checks](../verification/README.md)

The reset error and heat can be traded against each other even when the bath hardware and temperature are fixed. In the paired bath's critical window, the same ordering of bath energies gives a lower bound for every joint unitary and a construction that achieves it on arbitrary inputs. Some positive error targets attain the entropy-decrease heat even when vanishing-error reset at the same temperature incurs positive excess heat.

## Optimal worst-input heat

Use the [paired bath](model.md#2-memory-and-complete-bath), with $`d\ge2`$, $`\alpha=\beta\Delta>0`$ and $`N(\delta_N/\Delta)^2\to c\in(0,\infty)`$. Set $`p=(1+e^\alpha)^{-1}`$, $`\sigma^2=2p(1-p)c`$ and $`U\sim\mathcal N(-\alpha\sigma^2,\sigma^2)`$. The limiting shell count of the [critical heat theorem](critical_heat.md#counting-thermally-occupied-shells) is

```math
A(u)=\sum_{m\in\mathbb Z}e^{\alpha m}\Phi\!\left(\frac{u-m}{\sigma}\right),
\qquad A(u+1)=e^\alpha A(u).
```

Here $`\Phi`$ is the standard normal cumulative distribution function. For a dimensionless failure penalty $`\lambda\ge0`$, define the increasing map $`T_\lambda`$ and its mean displacement by

```math
A(T_\lambda(u))+(d-1)A(T_\lambda(u)-\lambda)=dA(u),
\qquad V(\lambda)=\mathbb E[T_\lambda(U)-U].
```

For a target half-diamond error $`\varepsilon\in(0,1-1/d)`$, there is a unique $`\lambda>0`$ such that

```math
\varepsilon=V'(\lambda)
=\mathbb E\frac{(d-1)A'(T_\lambda(U)-\lambda)}
{A'(T_\lambda(U))+(d-1)A'(T_\lambda(U)-\lambda)}.
```

For every sequence of allowed joint unitaries whose half-diamond errors to reset have limit superior at most $`\varepsilon`$, the limit inferior of $`\beta Q_N(I_d/d)`$, and hence of $`\beta\max_\rho Q_N(\rho)`$, is at least

```math
\mathcal H_c(d,\alpha;\varepsilon)
=\alpha\bigl[V(\lambda)-\lambda\varepsilon\bigr].
```

One predetermined unitary per bath size attains this heat uniformly over memory inputs and has half-diamond error tending to $`\varepsilon`$. It acts on the stated memory and bath, including the pairs it uses as controls. The endpoints are the [critical heat](critical_heat.md#the-exact-heat-curve) at $`\varepsilon=0`$ and zero heat at $`\varepsilon=1-1/d`$. A larger allowed error also has zero optimal heat. Control time and circuit size retain the [model's resource conventions](model.md#3-allowed-operation-and-resource-boundary).

## Rearrangement and the limiting slope

Write $`\epsilon_N=1-\langle 0|\mathcal N_N(I_d/d)|0\rangle`$ for the failure probability on the mixed memory. Penalize that failure by assigning dimensionless output energy $`H_{B,N}/\Delta+\lambda P_{\mathrm{fail}}`$, with the bath and memory terms extended by their identity factors. The trace rearrangement inequality minimizes the expectation of this observable by matching descending initial eigenvalues to ascending effective output energies. This is a basis permutation and gives the minimum of $`Q_N(I_d/d)/\Delta+\lambda\epsilon_N`$ over arbitrary joint unitaries. Denote the minimum by $`V_N(\lambda)`$.

At dimensionless energy $`x`$ the destination count is $`B_N(x)+(d-1)B_N(x-\lambda)`$, where $`B_N`$ counts bath states. The source count is $`dB_N(x)`$. At $`x=j+u`$, with $`j`$ a typical excitation shell, divide by $`\binom{2N}{j}`$ and use [the uniform shell-count limit](critical_heat.md#counting-thermally-occupied-shells). It applies to both real offsets $`u`$ and $`u-\lambda`$ on every fixed compact set. Strict and weak finite counts share the same continuous limits, so an arbitrary tie order gives the same limiting quantile. Sorting shifts any rank's effective energy by an amount in $`[0,\lambda]`$, since passing from the unpenalized to the penalized list shifts every entry by an amount in that interval. The displaced rank therefore converges under Gibbs sampling to $`T_\lambda(U)-U`$, and the uniform bound permits taking its expectation. Thus $`V_N(\lambda)\to V(\lambda)`$ for every fixed real $`\lambda\ge0`$.

The map satisfies $`T_\lambda(u+1)=T_\lambda(u)+1`$. The implicit derivative is smooth and periodic in $`u`$, and is bounded between zero and one. Differentiation under the expectation gives the displayed formula for $`V'`$. Every optimizer's failure is a supergradient of the concave function $`V_N`$, since the same unitary is a candidate at nearby penalties. At a fixed $`\lambda>0`$, its failure lies between the two neighboring secant slopes. First take $`N\to\infty`$ at fixed secant width, then let the width tend to zero. Every choice of sorted optimizer then has $`\epsilon_N\to V'(\lambda)`$ and unpenalized heat tending to $`\alpha[V(\lambda)-\lambda V'(\lambda)]`$ in $`\beta Q`$ units. This also covers ties in the effective energy. For any allowed protocol, subtract $`\lambda\epsilon_N`$ from its penalized lower bound and use the half-diamond upper bound on $`\epsilon_N`$. For targets above $`1-1/d`$, the unpenalized rearrangement already bounds heat on the mixed input below by zero.

### Strict decrease of the failure probability

Abbreviate $`x=T_\lambda(u)`$, $`a(x)=A'(x)`$, $`b(x)=(d-1)A'(x-\lambda)`$, and $`g(x)=a(x)b(x)/(a(x)+b(x))`$. A second implicit derivative gives $`\partial_\lambda^2T_\lambda(u)=-g'(x)/(a(x)+b(x))`$. On the circle, the [folded Gibbs density](critical_heat.md#resonance-and-limiting-cases) is $`K e^{-\alpha u}A'(u)`$, where $`K=e^{-\alpha^2\sigma^2/2}`$. Change variable to $`x=T_\lambda(u)`$ and write $`S=T_\lambda^{-1}`$. The new density is $`(K/d)e^{-\alpha S(x)}(a(x)+b(x))`$. Integration by parts over one period gives

```math
V''(\lambda)=-\frac{\alpha K}{d}\int_0^1
e^{-\alpha S(x)}S'(x)g(x)\,dx <0.
```

The boundary term cancels because $`S(x+1)=S(x)+1`$ and $`g(x+1)=e^\alpha g(x)`$. The integrand is strictly positive. At zero penalty $`V'(0)=1-1/d`$. At infinite penalty $`T_\lambda(u)`$ tends to $`A^{-1}(dA(u))`$, the displacement remains bounded by the full-reset result, and concavity with bounded $`V`$ gives $`V'(\lambda)\to0`$. This proves uniqueness of the penalty at each interior error.

## One unitary for every input

Sorting gives the mixed-input population and heat. To make that same operating point apply to an unknown memory whose reference is untouched, reserve $`m_N=\lceil\sqrt N\rceil`$ pairs from the specified bath and sort with the remaining pairs. Their detuning still obeys $`(N-m_N)(\delta_N/\Delta)^2\to c`$.

The reserve is diagonal in its product energy basis and its largest microstate probability is at most $`e^{-\kappa m_N}`$ for a fixed $`\kappa>0`$ at the given temperature and gap. Sort its microstates into $`d^2`$ buckets, assigning each next microstate to the bucket with least probability so far. The largest and smallest bucket weights differ by at most the largest microstate probability. Indeed, inserting an atom of weight at most that value into the lightest bucket preserves that bound. The finite set of weights approaches the uniform distribution with exponentially small total variation in $`m_N`$.

Apply the unitary controlled by the reserve bucket projectors with the $`d^2`$ Weyl operators on the memory, followed by the sorted permutation on the memory and the other pairs. The reserve keeps its labels and the controlled unitary commutes with its Hamiltonian. Tracing out the reserve gives the corresponding Weyl average on the memory, within $`O(e^{-\kappa m_N})`$ in diamond norm of complete depolarization. Ideal depolarization followed by sorting replaces every input by the same diagonal output on the memory, including when the input is entangled with a reference. Its half-diamond distance to pure reset is exactly the sorted channel's mixed-input population failure. The actual distance differs by at most the twirl error. The heat measured on the other pairs differs by at most $`O(Ne^{-\kappa m_N})`$ uniformly over inputs since their energy range grows linearly with $`N`$. The reserve contributes zero heat. At the zero-heat endpoint, Weyl averaging alone suffices. At the zero-error endpoint, use the [full-reset construction](critical_heat.md#the-sorted-permutation).

## When the entropy-decrease heat is attainable

For an interior target $`\varepsilon`$, let

```math
\lambda_* = \frac1\alpha\ln\frac{(d-1)(1-\varepsilon)}{\varepsilon},
\qquad Z_\lambda=1+(d-1)e^{-\alpha\lambda},
\qquad s_* = \frac1\alpha\ln\frac{d}{Z_{\lambda_*}}.
```

The entropy-decrease heat $`\ln d-h(\varepsilon)-\varepsilon\ln(d-1)`$ in units of $`k_{\rm B}T`$ is attained **exactly when both $`\lambda_*`$ and $`s_*`$ are integers**. This holds for every finite positive $`c`$. At generic interior errors the excess is strictly positive.

To prove necessity, let $`q_\lambda`$ be the memory Gibbs state with weights $`1/Z_\lambda`$ in the reset state and $`e^{-\alpha\lambda}/Z_\lambda`$ in each other label. For any final joint state $`\rho'_{SB}`$ from the maximally mixed memory, entropy preservation gives

```math
D(\rho'_{SB}\Vert q_\lambda\otimes\tau_{B,N})
=\beta Q_N(I_d/d)-\ln d+\ln Z_\lambda+\alpha\lambda\epsilon_N.
```

If the entropy-decrease bound is reached along a sequence at the required error, its strictly decreasing dependence on error in the interior forces $`\epsilon_N\to\varepsilon`$ along any saturating subsequence. The relative entropy at $`\lambda_*`$ then tends to zero. The sorted permutation minimizes it by the same rearrangement. For this permutation, write $`D_N`$ for the effective energy shift of a sampled input eigenstate. The ratio of its output law to the diagonal reference $`q_{\lambda_*}\otimes\tau_{B,N}`$ is $`(Z_{\lambda_*}/d)e^{\alpha D_N}`$. It is bounded above and below uniformly in $`N`$ because $`D_N\in[0,\lambda_*]`$. Pinsker's inequality and the vanishing relative entropy force the ratio to one in probability under the sorted law. The shift converges to $`T_{\lambda_*}(U)-U`$. Continuity and full support of $`U`$ then give $`T_{\lambda_*}(u)=u+s_*`$ for every $`u`$.

Substitute this translation into the rank equation. The zero and first Fourier coefficients of $`e^{-\alpha u}A(u)`$ are nonzero by the [shell-count Fourier formula](critical_heat.md#resonance-and-limiting-cases). Their equations differ only in phase. The zero mode gives $`e^{\alpha s_*}(1+w)=d`$, where $`w=(d-1)e^{-\alpha\lambda_*}>0`$. The first mode consequently requires

```math
e^{2\pi i s_*}\bigl(1+w e^{-2\pi i\lambda_*}\bigr)=1+w.
```

Equality in the triangle inequality forces $`\lambda_*`$ to be an integer, and the remaining phase forces $`s_*`$ to be an integer. Conversely, if both are integers, the count's shift law gives $`T_{\lambda_*}(u)=u+s_*`$. Its failure derivative is $`w/(1+w)=\varepsilon`$. The resulting heat $`\alpha(s_*-\lambda_*\varepsilon)`$ is the entropy-decrease bound and the in-bath construction attains it.

For example, let $`d=2`$, $`\phi=(1+\sqrt5)/2`$, and $`\alpha=\ln\phi`$. At $`\lambda_*=3`$ we have $`s_*=1`$ because $`\phi+\phi^{-2}=2`$. Error $`1/(1+\phi^3)\simeq0.190983`$ thus gives heat about $`0.205502\,k_{\rm B}T`$, exactly the entropy-decrease heat. At the same temperature and any positive finite $`c`$, full reset has positive excess because $`\ln2/\ln\phi`$ is not an integer.

## Source comparison

[Mohammady, Mohseni and Omar](../references/LITERATURE.md#mmo16) optimize finite probabilistic erasure using spectral majorization. The new limit evaluates the entire accuracy curve of one prescribed diverging bath family and promotes the sorted mixed-input result to a reference-safe channel using only that bath. [Allahverdyan, Hovhannisyan, Janzing and Mahler](../references/LITERATURE.md#ahjm11) supply the identical-spin maximal-cooling benchmark. The positive critical spread here retains a discrete saturation condition at finite error. [Reeb and Wolf](../references/LITERATURE.md#rw14) supply the relative-entropy identity that tests equality.
