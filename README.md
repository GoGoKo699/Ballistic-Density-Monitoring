# Ballistic Density Monitoring

**How far must a continuous density monitor reach to see ballistic transport at fixed readout gain?** In a periodic free-fermion chain of $`L`$ sites, the longest density wave evolves on a time scale proportional to $`L`$. Monitoring every site changes that signal, even if the currents are combined afterward into the same Fourier mode.

For an array of real, time-independent density couplings with a translation-invariant Gram matrix, let $`\ell`$ be the maximum number of consecutive sites that any detector may touch. At fixed, positive gain on the longest nonzero density mode, the raw stationary homodyne covariance can converge to the unmonitored ballistic curve precisely when

```math
\frac{\ell}{L^{1/3}}\longrightarrow\infty.
```

Place a translated parabolic coupling profile at each site and combine the output currents in the sine and cosine modes. This attains the threshold with continuous measurement throughout the lag. At critical span $`\ell\sim cL^{1/3}`$, its covariance converges to the return of a relative-coordinate walk with quadratic damping. At a fixed small nonzero ballistic lag, every array with this critical span has a nonvanishing distortion.

| Physical coupling | Gain-normalized covariance on the ballistic time scale |
| --- | --- |
| Individual site monitors | Tends to 1, while the bare curve is $`J_0(\tau)`$. |
| Translated parabolic profiles with supercritical span | Converges to $`J_0(\tau)`$ uniformly over bounded scaled lags. |
| Two systemwide Fourier-mode meters | Backaction bias is $`O(L^{-2})`$ at bounded scaled lags. |

The gain is measured relative to unit white shot noise in the Fourier current. The localized array uses many meters and total squared coupling of order $`\kappa L/\ell`$, where $`\kappa`$ is the mode gain. Two Fourier currents suffice for readout. At fixed precision and gain, the number of independent records can be bounded independently of $`L`$. Each record still runs for time of order $`L`$ to reach a ballistic lag.

## Read the science

- [Model and relative-coordinate walk](science/model-and-walk.md)
- [Sharp detector-span threshold and construction](science/locality-threshold.md)
- [Record covariance, estimation and physical resources](science/record-readout.md)
- [Prior work and bibliography](references/RELATED_WORK.md)

The results concern the ideal nearest-neighbor model at infinite temperature, fixed uninterrupted monitoring, and the directly measured covariance. Switched measurements and inference that uses a model to undo backaction have different access assumptions.

## Learn and reproduce

The [learning guide](learning/README.md) connects Wiseman and Milburn's treatment of continuous homodyne measurement to the transport calculation. The [reading map](llms.txt) gives a shorter route by question.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

Read the [verification guide](verification/README.md) for what the finite-matrix checks establish. The analytical bounds prove the general threshold.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
