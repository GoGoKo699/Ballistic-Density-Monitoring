# The detector span threshold

Let $`\ell(L)`$ be the largest permitted span of each physical detector profile. A profile of span $`\ell`$ is supported in one contiguous cyclic arc of at most $`\ell`$ sites. The detector array must have translation-invariant Gram matrix and fixed gain $`\lambda_q=\kappa\gt 0`$ at $`q=2\pi/L`$. The dynamics and current normalization are given in [the model](model-and-walk.md).

There exists an array for which $`C_L(\tau/v_q)\to J_0(\tau)`$ uniformly on bounded scaled lags if and only if $`\ell(L)/L^{1/3}\to\infty`$. Translated parabolic profiles realize the sufficient range. When $`\ell=o(L^{1/3})`$, every admissible array instead gives the flat limit $`C_L(\tau/v_q)\to 1`$. At the critical scale $`\ell\sim c L^{1/3}`$, the parabolic profiles attain a limiting return curve with an explicit quadratic damping potential.

## Finite-support bound and optimum

Take $`1\le\ell\lt L`$ and set $`\mathsf A_\ell=2I-S_0-S_0^\mathsf T`$, the Dirichlet Laplacian on a path of $`\ell`$ sites. Here $`S_0`$ shifts by one with zero filling at the boundary. Rotate each profile into its supporting arc and extend by zero if its span is shorter. Its values $`h\in\mathbb R^\ell`$ then satisfy

```math
\|Tg-g\|_2^2=h^\mathsf T\mathsf A_\ell h,
\qquad
\Big|\sum_{j=1}^\ell h_j e^{iqj}\Big|\le \mathbf 1^\mathsf T|h|.
```

Taking the absolute value of each entry can only decrease the difference energy, including the boundary terms. Cauchy–Schwarz for the positive definite Dirichlet form yields

```math
\left(\mathbf 1^\mathsf T|h|\right)^2
 \le (\mathbf 1^\mathsf T\mathsf A_\ell^{-1}\mathbf 1)
      (|h|^\mathsf T\mathsf A_\ell|h|)
 \le \frac{\ell(\ell+1)(\ell+2)}{12}\, h^\mathsf T\mathsf A_\ell h.
```

The inverse applied to the all-ones vector gives the parabola $`p_j=j(\ell+1-j)/2`$ for $`1\le j\le\ell`$. It solves $`2p_j-p_{j-1}-p_{j+1}=1`$ with $`p_0=p_{\ell+1}=0`$. Summing it gives the coefficient displayed above. Sum the Fourier bound over the detector profiles and use the exact gain and damping formulas to obtain

```math
d_1\ge \frac{6\kappa}{\ell(\ell+1)(\ell+2)}.
```

For the exact finite-$`q`$ optimum, put $`a_j=\cos(q(j-(\ell+1)/2))`$ and $`b_j=\sin(q(j-(\ell+1)/2))`$. The largest possible ratio of squared Fourier amplitude to difference energy is

```math
\eta_\ell(q)=\max\{a^\mathsf T\mathsf A_\ell^{-1}a,\ b^\mathsf T\mathsf A_\ell^{-1}b\}.
```

Indeed, after setting $`w=\mathsf A_\ell^{1/2}h`$, the ratio is the Rayleigh quotient of the sum of projections weighted by the squared norms of $`\mathsf A_\ell^{-1/2}a`$ and $`\mathsf A_\ell^{-1/2}b`$. Those vectors are orthogonal by reflection symmetry of the Laplacian and opposite parities of $`a,b`$. Choose $`h=\mathsf A_\ell^{-1}a`$ or $`\mathsf A_\ell^{-1}b`$ according to the larger value. Use every cyclic translate of this zero-padded profile as one physical detector and multiply each by $`\sqrt\kappa/|\sum_j h_j e^{iqj}|`$. The Gram matrix is then translation invariant and the gain is $`\kappa`$. The per-profile quotient bound sums over all profiles, so this construction attains the exact minimum

```math
d_{1,\min}=\frac{\kappa}{2\eta_\ell(q)}.
```

For the simpler parabolic construction use $`h=p`$ in the same recipe. Its centered Fourier amplitude is real by reflection symmetry. For $`q\ell\to 0`$, this amplitude equals $`\sum_j p_j[1+O((q\ell)^2)]`$, since the centered cosine differs uniformly from one by $`O((q\ell)^2)`$. The difference energy is $`p^\mathsf T\mathsf A_\ell p=\sum_j p_j`$. Hence the parabola attains the lower bound on $`d_1`$ to relative error $`O((q\ell)^2)`$. More generally, if $`\ell\le L/4`$, the cosine is uniformly bounded below by $`\cos(\pi/4)\gt 0`$ on the supporting arc. This gives $`d_1=O(\kappa/\ell^3)`$ there.

## From adjacent damping to the measured covariance

Put $`t=\tau/v_q`$ and $`x=d_1t`$. Expand the finite-ring propagator in the hopping, keeping the diagonal damping exact. An order-$`m`$ path from the origin is specified by its $`m`$ directions and ordered jump times. Its damping factor is the exponential of minus the sum of the rates along the path multiplied by the corresponding dwell times. Any visited relative coordinate can be lifted to an integer with magnitude at most $`m`$. Since $`d_r\le r^2d_1`$, the total departure of the damping factor from one is at most $`\min(m^2x,1)`$. The sum of absolute undamped path weights, including their time integrals and all directions, is at most $`\tau^m/m!`$. In particular, with $`\Delta C_L(\tau)=C_L(t)-C_L^{(0)}(t)`$,

```math
|\Delta C_L(\tau)|\le \min(x,1)\sum_{m\ge 2}\frac{m^2\tau^m}{m!}.
```

To bound this difference from below at small scaled lag, the two-hop paths leave $`0`$, dwell at $`+1`$ or $`-1`$, and return. Both undamped path weights have a minus sign. For an intermediate dwell fraction $`u`$, removing that negative contribution by damping gives exactly the positive second-order difference

```math
b_2(\tau,x)=\frac{\tau^2}{2}\int_0^1(1-u)(1-e^{-xu})\,du
 \ge \frac{1-e^{-1}}{12}\tau^2\min(x,1).
```

The lower bound uses $`1-e^{-xu}\ge (1-e^{-1})u\min(x,1)`$ for $`0\le u\le 1`$. No one-hop or three-hop path can return on a ring with $`L\ge 5`$. The absolute sum from order four onward is at most $`\min(x,1)\sum_{m\ge4}m^2\tau^m/m!`$. The sum is $`O(\tau^4)`$ as $`\tau\downarrow0`$. Choose a fixed positive $`\tau_*`$ small enough that the tail is at most half of the displayed two-hop lower coefficient. Then at that lag, uniformly in $`L`$ and the allowed detector rates,

```math
\Delta C_L(\tau_*)\ge c_*\min(d_1\tau_*/v_q,1)
```

for a constant $`c_*\gt 0`$. The upper and lower bounds give an exact criterion for a sequence of arrays to reproduce the bare curve on bounded scaled lags, namely $`d_1/v_q\to0`$.

Since $`v_q\sim 4\pi J/L`$, the finite-support bound forces $`\ell/L^{1/3}\to\infty`$ for any preserving array. In the other direction, for such a span cap, use a parabolic array of span $`\min\{\ell,\lfloor L/4\rfloor\}`$. Then $`d_1/v_q=O(L/\ell^3)`$ when $`\ell\le L/4`$ and $`O(L^{-2})`$ when the smaller span $`\lfloor L/4\rfloor`$ is used. The covariance upper bound and convergence of the bare target prove sufficiency. For necessity, a sequence that fails the span condition has a subsequence with $`\ell=O(L^{1/3})`$, on which the fixed-lag lower bound separates the measured curve from the bare one.

When $`\ell=o(L^{1/3})`$, the same support bound forces $`d_1/v_q\to\infty`$. For any fixed positive scaled lag and fixed hop order, a nonconstant return path visits $`+1`$ or $`-1`$ for a positive dwell time except on a set of zero integration measure. Its weight tends to zero. Dominated convergence with the absolute path bound leaves the zero-hop contribution, which is one. The limit is uniform on bounded scaled lags. For lags bounded away from zero, write the integral over dwell fractions and bound each fixed path by its damping at the smallest lag. Near zero, hopping contributions to the return are uniformly $`O(\tau^2)`$ for both curves.

## Critical parabolic array

Take $`\ell\sim c L^{1/3}`$ with $`0\lt c\lt \infty`$. The parabola attains $`d_1\sim 6\kappa/\ell^3`$. For each fixed integer $`r`$,

```math
\frac{d_r}{d_1}\longrightarrow r^2,
\qquad
\frac{d_r}{v_q}\longrightarrow \beta r^2,
\qquad
\beta=\frac{3\kappa}{2\pi Jc^3}.
```

To see the first limit, use the zero-padded parabola and its first difference $`h=(T-I)p`$. On its support, $`h`$ is an arithmetic progression of mesh one, with possible endpoint jumps of order $`\ell`$ into the zero region. For each fixed shift $`s`$, there are $`O_s(1)`$ nonoverlap sites and a bounded pointwise difference on the overlap. Thus $`\|T^s h-h\|_2^2=O_s(\ell^2)`$ while $`\|h\|_2^2=\ell(\ell+1)(\ell+2)/12`$. Telescoping the difference of length $`r`$ as the sum of $`|r|`$ shifted first differences gives the ratio. Translation and gain normalization cancel from the ratio of detector rates.

For every fixed hop order, the finite-ring return paths agree with those on the integer line once $`L`$ exceeds the order. Their normalized damping converges by the rate limit. Absolute summability gives the limiting covariance, uniformly on bounded scaled lags,

```math
C_\beta(\tau)=\langle 0\lvert
 \exp\left[\tau\left(\tfrac12(S-S^{-1})-\beta R^2\right)\right]
 \rvert 0\rangle,
\qquad R\lvert r\rangle=r\lvert r\rangle.
```

Here $`S`$ is the bilateral shift on the integer line. The exponential is defined by the diagonal damping semigroup with its bounded hopping perturbation, equivalently by the absolutely convergent path series. The critical curve is an attained limit for this array. The finite-$`q`$ optimization minimizes adjacent damping. The critical result makes no all-lag optimality claim for arbitrary competing profiles.

## Comparisons and physical cost

One detector per site with profile $`\sqrt\kappa\,\delta_x`$ gives $`K=\kappa I`$ and $`d_r=\kappa`$ at nonzero separation. Combining its currents produces a mode reading with the required gain, but this array is subcritical. At full span, two physical profiles given by the orthonormal cosine and sine vectors times $`\sqrt\kappa`$ give $`\lambda_{\pm q}=\kappa`$ and every other eigenvalue zero. Then

```math
d_r=\frac{2\kappa}{L}(1-\cos qr),
\qquad d_1/v_q=O(L^{-2}).
```

This gives an $`O(L^{-2})`$ covariance bias relative to the finite-ring bare dynamics, uniformly on bounded scaled lags. Within the unrestricted-span class these two modes also minimize each $`d_r`$ individually, because adding any other Fourier eigenvalue adds a nonnegative term to the rate.

For these two modes the leading signed bias is explicit. At fixed $`\tau\gt 0`$ the ratio $`d_r/d_1=(1-\cos qr)/(1-\cos q)`$ tends to $`r^2`$ at each fixed separation. Divide the path difference by $`d_1/v_q`$ and expand each path's damping to first order. The absolute coefficients are dominated by $`m^2\tau^{m+1}/m!`$, allowing the line limit and first-order expansion inside the sum. With $`U(s)=\exp[s(S-S^{-1})/2]`$ on the line, the limit is

```math
\lim_{L\to\infty}\frac{\Delta C_L(\tau)}{d_1/v_q}
 =-\int_0^\tau\langle0\lvert U(\tau-s) R^2 U(s)\rvert0\rangle\,ds
 = \frac{\tau^2 J_1(\tau)}{6}.
```

For the last equality insert $`e^{i\phi R}`$ between $`U(\tau-s)`$ and $`U(s)`$. In Fourier space this shifts momentum by $`\phi`$. The resulting return amplitude is the integral over a period of the exponential of two shifted sinusoidal phases, which is $`J_0\big(\sqrt{(\tau-s)^2+s^2+2s(\tau-s)\cos\phi}\big)`$. Its second derivative at zero is $`J_1(\tau)s(\tau-s)/\tau`$. Integration gives the formula. The sign can change with lag, so the fixed positive lower bound above is confined to small scaled lags.

A finite-span array can retain just two Fourier currents after combining its outputs, but its physical resources are different from the full-span two-detector construction. Cauchy–Schwarz bounds the squared Fourier amplitude of any profile by $`\ell\|g_\alpha\|_2^2`$. Therefore the total squared coupling strength obeys $`\sum_\alpha\|g_\alpha\|_2^2\ge \kappa L/\ell`$. Parabolic translations use strength of that order for $`\ell\le L/4`$ because $`\|p\|_2^2=\Theta(\ell^5)`$ and the calibrated Fourier amplitude before normalization is $`\Theta(\ell^3)`$. In contrast, the two full-span profiles use total squared strength $`2\kappa`$.

The translation construction uses $`L`$ physical detectors. In this class every nonzero profile of span at most $`\ell`$ has a Fourier polynomial of degree at most $`\ell-1`$ after translating to its arc. That polynomial vanishes at no more than $`\ell-1`$ distinct ring momenta. Each remaining eigenvalue of $`K`$ gets a positive contribution from this detector, so the rank of $`K`$, and thus the required number of independent detector profiles, is at least $`L-\ell+1`$. Current processing can reduce the number of stored channels while the underlying monitoring and its physical costs remain in effect.

[Science overview](README.md)
