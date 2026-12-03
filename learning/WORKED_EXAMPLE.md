# Worked example: matching three detector arrays

Consider a ring of $`L=16`$ sites with hopping $`J=1`$. Set $`q=2\pi/L=\pi/8`$ and target mode gain $`\kappa=1`$. Each array remains active during the entire lag. For an array obtained by translating a real profile $`ag`$ once to each site, two calibration formulas suffice.

```math
\lambda_q=a^2\left|\sum_x g_xe^{iqx}\right|^2,\qquad
d_1=\frac{a^2}{2}\sum_x(g_{x+1}-g_x)^2.
```

The translation sum cancels the factor $`1/L`$ in the Fourier expression. The second equation expresses damping of a coherence between neighboring sites. The sites outside a local profile have zero coefficient.

## Single-site meters

Use $`g=(1)`$ and translate it over the ring. Its Fourier magnitude is one and the two boundary differences have squares summing to two. Setting $`a=1`$ gives $`\lambda_q=1`$ and $`d_1=1`$.

## Overlapping three-site meters

Use $`g=(3,4,3)`$ at positions $`-1,0,1`$ and translate this profile over the ring. Its Fourier coefficient is $`4+6\cos q`$. The successive differences encountered through its support are $`3,1,-1,-3`$, whose squared sum is $`20`$. Choose $`a=(4+6\cos q)^{-1}`$. Then

```math
d_1=\frac{10}{(4+6\cos(\pi/8))^2}\simeq 0.110.
```

This profile is proportional to the discrete parabola for a three-site interval. The support bound gives $`d_1\geq 6/(3\cdot4\cdot5)=0.100`$. The difference reflects the finite target wave number.

## Two full Fourier-mode meters

The two couplings have profiles $`\sqrt{2/L}\cos(qx)`$ and $`\sqrt{2/L}\sin(qx)`$. These unit orthogonal profiles give $`\lambda_q=1`$. The adjacent coherence damping is $`d_1=(2/L)(1-\cos q)\simeq 0.00952`$.

| Array | Physical meters | Allowed span per meter | Total squared coupling | Adjacent damping |
| --- | ---: | ---: | ---: | ---: |
| Single-site | 16 | 1 | 16.0 | 1.00 |
| Translated three-site | 16 | 3 | 5.97 | 0.110 |
| Cosine and sine | 2 | 16 | 2.00 | 0.00952 |

The table uses the ring length as the allowed span for the full Fourier profiles. It counts physical meters before projecting to the retained Fourier current. For instance, the three-site total strength is $`16a^2(3^2+4^2+3^2)`$. The first two arrays each have sixteen meter records available, and one normalized linear combination delivers the chosen real Fourier signal with unit shot noise.

## Relating this calculation to the measured curve

At scaled lag $`\tau=1`$, the elapsed time is $`t=1/[4\sin(\pi/16)]\simeq 1.28`$. The products $`d_1t`$ are about $`1.28`$, $`0.14`$ and $`0.012`$ respectively. They quantify the damping that would accumulate if a path spent the full lag at adjacent separation. The exact record covariance also includes excursions to larger separations and averages over excursion durations.

For the large-ring comparison, $`t`$ grows proportionally to $`L`$ while the target gain stays fixed. Local parabolic profiles make $`d_1`$ of order $`\ell^{-3}`$, so making $`d_1t`$ vanish requires $`\ell/L^{1/3}\to\infty`$. The [return-path proof](../science/locality-threshold.md) explains why this product can also certify failure at a fixed small scaled lag. The [numerical checks](../verification/README.md) compare the full correlation curves.
