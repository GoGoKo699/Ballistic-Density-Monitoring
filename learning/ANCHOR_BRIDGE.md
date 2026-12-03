# From a homodyne current to a ballistic density mode

Howard M. Wiseman and Gerard J. Milburn, *Quantum Measurement and Control*, Cambridge University Press, first hardback, ISBN 978-0-521-80442-4, 2010 imprint. Chapter 4, pp. 148–215, develops quantum trajectories. Section 4.4 starts on p. 157 and §4.7 starts on p. 181. [Book record](https://doi.org/10.1017/CBO9780511813948) · [Publisher's contents](https://assets.cambridge.org/97805218/04424/frontmatter/9780521804424_frontmatter.pdf) · [Chapter 4](https://www.cambridge.org/core/books/abs/quantum-measurement-and-control/quantum-trajectories/A5EEB534E7E5024379C04F6585340057)

## Which parts of the book to use

| Source passage | Concept carried into this project | Project continuation |
| --- | --- | --- |
| §3.6, Lindblad form | Unconditional Markov evolution has a Hamiltonian term and a dissipator for each channel. | [Model and walk](../science/model-and-walk.md) |
| §4.4.2, continuum limit | A homodyne current increment contains a conditioned mean times the time step and a Wiener increment. | [Record readout](../science/record-readout.md) |
| §4.4.4, output field correlation functions | A current insertion changes the state used to predict a later current. The two-time signal is propagated by the unconditional generator between insertions. | [Record readout](../science/record-readout.md) |
| §4.7, monitoring in the Heisenberg picture | The same measured correlations can be propagated as observables. | [Model and walk](../science/model-and-walk.md) |

The publisher's book and chapter pages give bibliographic and access information. The steps and notation below supply the material used by the project.

## From one channel to an array

Use one fixed real density profile $`g_\alpha(x)`$ for each meter. Its Hermitian coupling operator is $`F_\alpha=\sum_xg_\alpha(x)(n_x-1/2)`$, where $`n_x`$ counts fermions at site $`x`$. In the book's vacuum homodyne convention, the measured quadrature of a channel operator $`c`$ is $`c+c^\dagger`$. For a channel with $`c=F_\alpha`$, the quadrature is $`2F_\alpha`$. The project uses a time-integrated record.

```math
dY_\alpha(t)=2\operatorname{Tr}(F_\alpha\rho_c(t))\,dt+dW_\alpha(t).
```

Here $`\rho_c`$ is the state conditioned on the past record and the independent Wiener increments $`dW_\alpha`$ have variance $`dt`$. On averaging the conditional evolution, each channel contributes the dissipator $`\mathcal D[F](\rho)=F\rho F-\{F^2,\rho\}/2`$. The unconditional stationary state in this model is $`\rho_*=I/2^L`$.

Write $`G_{\alpha x}=g_\alpha(x)`$ and $`K=G^{\mathsf T}G`$. For translation-invariant $`K`$, a real unit cosine or sine profile $`f`$ at wave number $`q`$ has $`Kf=\kappa f`$, where $`\kappa>0`$ is the required mode gain. The weighted sum with coefficients $`Gf/\sqrt\kappa`$ has unit shot noise and mean drift $`2\sqrt\kappa\langle A_f\rangle_c`$, where $`A_f=\sum_xf_x(n_x-1/2)`$. Thus the same gain convention applies to site meters, overlapping block meters, and the two full Fourier-mode meters.

## From the record to the theorem

At positive lag, a homodyne insertion acts on the state through an anticommutator with the channel operator. The maximally mixed state commutes with $`A_f`$. This turns the current covariance into a stationary density correlation propagated by the measured Liouvillian. In units of the equal-time density variance, it is

```math
C_L(t)=4\operatorname{Tr}\!\left[A_f e^{t\mathcal L}(A_f\rho_*)\right].
```

The positive-lag current covariance of the projected unit-noise current is $`\kappa C_L(t)`$ in the distributional current convention. Disjoint finite bins avoid the singular equal-time Wiener term. This construction provides the observable used for the benchmark without conditioning on particular outcomes.

The project adds three results to the textbook measurement framework. First, the same matrix $`K`$ determines how fast a coherence between two sites loses its phase, so classical mixing of currents leaves that damping unchanged. Second, the active free-fermion Hamiltonian moves a one-body coherence between separation coordinates. The density correlation is the resulting damped return amplitude; the bare return approaches $`J_0(\tau)`$ at ballistic scaled lag $`\tau=4J\sin(q/2)t`$. Third, the local support of the physical profile constrains its nearest-separation damping by a finite-interval Dirichlet inequality. A return-path expansion turns that cost into the required detector span.

Read the [locality proof](../science/locality-threshold.md) for the converse, the parabolic construction and the critical-scale limit. The [worked example](WORKED_EXAMPLE.md) evaluates the gain and damping directly for small arrays.
