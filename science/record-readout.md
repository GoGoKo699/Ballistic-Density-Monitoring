# Measuring the ballistic density covariance

The protocol records a spatial Fourier component of the homodyne currents while the chain continues to evolve. Two disjoint time bins give an estimate of the density covariance. Every record contributes, and the monitor array stays on throughout the delay.

## The signal and its gain

Let $`n_x=c_x^\dagger c_x`$ and let $`g_\alpha(x)`$ be the real coupling profile of physical detector $`\alpha`$. Write $`G_{\alpha x}=g_\alpha(x)`$ and $`K=G^\mathsf{T}G`$. The Hermitian measurement operators and ideal homodyne records are

```math
F_\alpha=\sum_xg_\alpha(x)(n_x-1/2),\qquad
dY_\alpha(s)=2\langle F_\alpha\rangle_c\,ds+dW_\alpha(s).
```

The Wiener innovations are independent across physical channels. The unconditioned generator is $`\mathcal L(\rho)=-i[H,\rho]+\sum_\alpha\mathcal D[F_\alpha](\rho)`$, with $`\mathcal D[F](\rho)=F\rho F-\{F^2,\rho\}/2`$. Hermiticity makes the generator unital, so $`\rho_*=I/2^L`$ is stationary. An independent preparation can sample a uniformly random occupation bit string in each run, averaging to $`\rho_*`$.

At the longest nonzero wave number $`q=2\pi/L`$ on the ring with $`L\ge5`$, choose either real, unit-norm Fourier profile $`f_x=\sqrt{2/L}\cos(qx)`$ or $`f_x=\sqrt{2/L}\sin(qx)`$. A real translation-invariant Gram matrix has $`Kf=\lambda_q f`$. The matched gain is $`\kappa=\lambda_q\gt 0`$. Define

```math
A=\sum_x f_x(n_x-1/2),\qquad
w=Gf/\sqrt{\kappa},\qquad dY_f=w^\mathsf{T}dY.
```

Since $`\lVert w\rVert_2=1`$ and $`G^\mathsf{T}w=\sqrt{\kappa}f`$, the combined current obeys $`dY_f=2\sqrt{\kappa}\langle A\rangle_c\,ds+dW_f`$, with unit shot noise. Thus $`\kappa`$ sets the squared signal coefficient relative to that shot noise through the factor $`4\kappa`$. The same gain convention applies to the sitewise, localized, and full Fourier arrays.

## Why the current covariance contains the monitored evolution

For the full ideal record, the coefficient of $`dW_\alpha`$ in the conditional state equation is

```math
F_\alpha\rho_c+\rho_cF_\alpha-2\langle F_\alpha\rangle_c\rho_c.
```

Set $`F=\sqrt{\kappa}A`$ for the combined current. Multiplying the infinitesimal state update by the increment $`dY_f(s)`$ and averaging conditionally at time $`s`$ inserts $`F\rho_c+\rho_c F`$ times $`ds`$. The current drift supplies the $`2\langle F\rangle_c\rho_c`$ term that cancels the subtraction in the innovation coefficient. Averaging future increments propagates the resulting signed operator by $`e^{t\mathcal L}`$, since the unobserved propagation is linear. For strictly positive separation $`t`$, the covariance density therefore satisfies

```math
\begin{aligned}
\frac{\mathbb E[dY_f(t_2)dY_f(t_1)]}{dt_2\,dt_1}
 &=2\mathrm{tr}\!\left[F e^{t\mathcal L}(F\rho_*+\rho_*F)\right]\\
 &=4\kappa\mathrm{tr}\!\left[A e^{t\mathcal L}(A\rho_*)\right]
 =\kappa C_L(t),\\[2pt]
C_L(t)&=4\mathrm{tr}\!\left[A e^{t\mathcal L}(A\rho_*)\right].
\end{aligned}
```

Here $`t=t_2-t_1\gt 0`$. The identity state commutes with $`A`$, and each centered occupation has variance $`1/4`$ in that state. The normalized covariance has $`C_L(0)=1`$ by continuity from positive lags. The white-noise contact term lies on the equal-time diagonal and contributes zero to disjoint-bin products. The [relative walk](model-and-walk.md) evaluates $`C_L(t)`$ and retains the backaction of all measurements between the two bins.

## Finite bins and independent records

Choose physical bin width $`\Delta\gt 0`$ and center separation $`t\gt \Delta`$. For a bin $`B`$ of width $`\Delta`$, record

```math
X_B=\frac{\int_B dY_f(s)}{\sqrt{\kappa}\,\Delta}.
```

The bin means vanish in the stationary ensemble. Taking $`B_1=[0,\Delta]`$ and $`B_2=[t,t+\Delta]`$ gives the exact expectation

```math
\mathbb E[X_{B_1}X_{B_2}]
=\frac1{\Delta^2}\int_0^\Delta\!\int_0^\Delta C_L(t+u-v)\,du\,dv.
```

The variance of each product is bounded independently of $`L`$ at fixed gain and bin width. In the occupation basis the variables $`n_x-1/2`$ are independent symmetric signs of magnitude $`1/2`$ under $`\rho_*`$, giving

```math
\mathrm{tr}(A^4\rho_*)=\frac{3-2\sum_x f_x^4}{16}\le\frac3{16}.
```

For the drift part of $`X_B`$, Jensen's inequality for time averaging and for the spectral distribution of $`A`$ in $`\rho_c(s)`$ bounds its fourth moment by $`16\mathrm{tr}(A^4\rho_*)\le3`$. The shot-noise part is a Wiener increment divided by $`\sqrt{\kappa}\Delta`$ and has fourth moment $`3/(\kappa\Delta)^2`$. The triangle inequality for the fourth-moment norm combines the bounds without an independence assumption between drift and noise. Cauchy–Schwarz then bounds the product's second moment by $`3(1+1/\sqrt{\kappa\Delta})^4`$.

For additive statistical error $`\varepsilon`$ with failure probability at most $`\delta`$, a median of means uses $`O(\varepsilon^{-2}\log(1/\delta))`$ independent trajectories at fixed $`\kappa,\Delta`$. Each trajectory takes time $`t+\Delta`$, which is $`\Theta(L)`$ at a fixed positive ballistic lag $`\tau=v_q t`$, where $`v_q=4J\sin(q/2)`$. These costs are per chosen lag. The stated record count controls the statistical error in the binned covariance. The systematic error relative to bare evolution is governed by the [locality threshold](locality-threshold.md).

The binning changes the monitored point covariance by at most $`O(v_q^2\Delta^2)`$. Let $`M=V-D`$ be the relative-walk generator. The return state has zero diagonal damping, so both $`M\lvert 0\rangle`$ and $`M^\dagger\lvert 0\rangle`$ have norm at most $`v_q`$. Write the second derivative as $`\langle 0\lvert M e^{tM}M\rvert 0\rangle`$ and use contractivity to bound its absolute value by $`v_q^2`$. The bin offsets have mean zero, which cancels the linear term. This estimate also applies to the bare covariance. Fixed-width bins therefore preserve both the ballistic limit for the localized construction and the $`O(L^{-2})`$ systematic error of full Fourier monitoring on bounded scaled-time intervals away from zero.

## Physical detectors and recorded currents

Postprocessing the currents changes the measured output statistic. The dissipator is fixed by the physical array $`G`$ before any current is combined or discarded. For instance, sitewise profiles $`g_\alpha(x)=\sqrt{\kappa}\,\delta_{\alpha x}`$ give the same unit-noise Fourier signal coefficient as two full Fourier couplings. Their Gram is $`\kappa I`$, so first-neighbor coherences decay at rate $`\kappa`$. Taking a Fourier sum of those sitewise currents leaves the decay rate intact. The two full Fourier profiles have a Gram with only the $`q`$ and $`-q`$ eigenvalues nonzero.

The aggregate squared physical coupling and the number of physical detector channels are distinct resources from the gain and the number of retained currents. With profiles supported in arcs of at most $`\ell`$ sites, the fixed gain implies

```math
\kappa=\frac1L\sum_\alpha\left|\sum_x g_\alpha(x)e^{iqx}\right|^2
\le\frac{\ell}{L}\sum_\alpha\lVert g_\alpha\rVert_2^2
=\frac{\ell}{L}\mathrm{tr}K.
```

Hence $`\mathrm{tr}K\ge\kappa L/\ell`$. For $`\ell\le L/4`$, the translated parabolic array attains this order. Its total coupling is $`\kappa L\lVert p\rVert_2^2/|\sum_xp_xe^{iqx}|^2`$ for the single profile $`p`$. The positive supported shape has $`\lVert p\rVert_2^2/(\sum_xp_x)^2=\Theta(1/\ell)`$, and the Fourier phase varies by at most $`\pi/2`$ across the arc. A uniform $`O(1)`$ aggregate-coupling budget at fixed gain therefore requires extensive span. At $`\ell\lt L`$, the Fourier transform of any nonzero profile, after translating its support arc, is a polynomial of degree at most $`\ell-1`$ evaluated at $`L`$ distinct roots of unity. The positive sum of squared Fourier amplitudes defining the Gram eigenvalues then gives $`\mathrm{rank}K\ge L-\ell+1`$. At least that many physical channels are required, since $`K=G^\mathsf{T}G`$. The translated construction uses $`L`$ physical channels, and retaining one Fourier current suffices for one real-mode autocovariance.

The preservation statement concerns this gain-normalized covariance under fixed, uninterrupted coupling. It leaves open alternative estimators that fit or invert the monitored dynamics and experimental procedures that switch the measurement off between probes.

[Science overview](README.md)
