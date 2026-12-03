# Numerical verification

From the repository root, run the following commands with Python 3.12.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The script checks three parts of the model.

1. **Relative-walk reduction.** It builds the full fermionic Fock-space Lindblad generator on rings of four to six sites and compares its tracial density correlations with the relative-coordinate walk. The 45 comparisons cover different Fourier modes, detector spans, and time lags. They include both signs of the boundary twist.
2. **Gain and detector resources.** It solves 12 finite support-constrained problems by generalized diagonalization and by an independent banded Dirichlet solve. The translated optimal profiles attain the computed rates. The script also checks the total coupling lower bound, the circular shift bound, and two examples of physical meter rank.
3. **Ballistic scaling.** It compares four sequences of finite rings with sitewise, subcritical, critical, and supercritical detector spans. Two global Fourier meters furnish a separate reference. The large-ring calculation restricts the relative walk to separations at most 16 sites from the origin. A discarded return path must make at least 34 hops. The absolute time-ordered weights of all returns with that many hops or more are bounded by the corresponding exponential-series tail at the scaled lag.

As a reproducibility check, at hopping 1, gain 0.7, and scaled lag 1.5, the unmonitored infinite-ring return is **0.51182767**. The predicted critical limiting return for the translated parabolic profiles is **0.57612967**. At 64,000 sites the script gives 0.572099 for the critical profile, 0.512101 for the supercritical profile, and a bias of about 1.12 × 10⁻¹⁰ for the global reference.

These computations use the stationary correlation under the measurement-averaged generator. They do not simulate individual homodyne trajectories. See the [readout derivation](../science/record-readout.md) for the current covariance and its sampling cost, and the [locality theorem](../science/locality-threshold.md) for the asymptotic support threshold.
