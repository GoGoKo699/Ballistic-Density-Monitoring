# Thirty milestones

The first fourteen milestones build the measurement and transport framework. The last sixteen follow the detector constraint through the construction, converse and measurement record.

## Background and preliminaries

### M01 · Site occupations

**Question** What can fluctuate at one fermion site at infinite temperature?

**Understanding target** Explain why the centered occupation has mean zero, values ±1/2 and variance 1/4 in the maximally mixed state.

**Dependencies and connection** Start with the operator read by each meter. It will become one component of a spatial signal.

[Model and walk](../science/model-and-walk.md)

### M02 · Hopping and coherence

**Question** Which operators describe motion away from a site?

**Understanding target** Connect nearest-neighbor hopping with off-diagonal one-body coherences and distinguish a density from a coherence between two sites.

**Dependencies and connection** Build on M01. A density becomes a coherence under the evolution used to measure transport.

[Model and walk](../science/model-and-walk.md)

### M03 · A detector profile

**Question** What is a detector's spatial span?

**Understanding target** Identify the real weight assigned to each site, the resulting Hermitian density coupling and the smallest contiguous arc containing its support.

**Dependencies and connection** Build on M01. The profile describes a physical interaction before any meter outputs are combined.

[Model and walk](../science/model-and-walk.md)

### M04 · The conditioned current

**Question** What is recorded during a short time interval?

**Understanding target** Read the homodyne increment as a conditioned quadrature mean times the time step plus a Wiener increment with variance equal to that time step.

**Dependencies and connection** Use M03. The unit-noise convention will let different physical arrays be compared at fixed gain.

[Wiseman–Milburn §4.4.2](ANCHOR_BRIDGE.md#which-parts-of-the-book-to-use) · [Record readout](../science/record-readout.md)

### M05 · Averaging trajectories

**Question** How does averaging over the record change the description of the dynamics?

**Understanding target** Relate the conditioned state to the unconditional Lindblad generator and check that Hermitian couplings leave the maximally mixed state stationary.

**Dependencies and connection** Use M02 and M04. The unconditional dynamics govern the interval between two current insertions.

[Wiseman–Milburn §3.6](ANCHOR_BRIDGE.md#which-parts-of-the-book-to-use) · [Record readout](../science/record-readout.md)

### M06 · Coherence decay

**Question** Why does a meter dephase two different sites even when its mean signal is small?

**Understanding target** Derive the half-squared difference of the two density weights from the nested commutator for a one-body coherence.

**Dependencies and connection** Use M02, M03 and M05. Microscopic difference of couplings will later set the minimal damping cost.

[Model and walk](../science/model-and-walk.md)

### M07 · Fourier modes on the ring

**Question** Which spatial pattern travels on the longest ballistic scale?

**Understanding target** Identify the cosine and sine modes at q = 2π/L, explain their degeneracy and normalize either one to unit Euclidean length.

**Dependencies and connection** Use M01 and M03. The chosen long wave specifies what is held fixed across detector designs.

[Model and walk](../science/model-and-walk.md)

### M08 · The coupling Gram matrix

**Question** What does a translation of the entire array leave invariant?

**Understanding target** Construct K as the sum of profile outer products and explain why translation invariance makes the Fourier modes eigenvectors of K.

**Dependencies and connection** Use M03 and M07. The single matrix will encode both the observable gain and the unconditional damping.

[Model and walk](../science/model-and-walk.md)

### M09 · Unit-noise mode gain

**Question** Which linear sum of currents reports the chosen wave at fixed shot noise?

**Understanding target** Explain why weighting the currents by Gf divided by the square root of κ gives unit Wiener variance and drift proportional to the chosen density mode.

**Dependencies and connection** Use M04 and M08. This normalizes the observed signal for the fair comparison.

[Record readout](../science/record-readout.md)

### M10 · Current insertion

**Question** Why does a noise increment at the first time affect a later current?

**Understanding target** Interpret the positive-lag current correlation using the anticommutator insertion followed by unconditional propagation, and use the stationary state to simplify it.

**Dependencies and connection** Use M04, M05 and M09. This identifies the quantity whose disturbance the theorem will bound.

[Wiseman–Milburn §§4.4.4 and 4.7](ANCHOR_BRIDGE.md#which-parts-of-the-book-to-use) · [Record readout](../science/record-readout.md)

### M11 · Two-time density correlation

**Question** Why is the positive-lag signal divided by the equal-time density variance?

**Understanding target** Explain the factor of four for the unit real Fourier density and distinguish the regular covariance at positive lag from the equal-time noise term.

**Dependencies and connection** Use M01, M07 and M10. The normalized correlation has a common unit initial value across designs.

[Record readout](../science/record-readout.md)

### M12 · One-body momentum block

**Question** Why does a density mode evolve in a single wave-number block?

**Understanding target** Use simultaneous translations of both endpoints to fix the center momentum and describe each one-body coherence by its separation.

**Dependencies and connection** Use M02, M06 and M08. The original operator propagation now acts on one lattice coordinate.

[Model and walk](../science/model-and-walk.md)

### M13 · Bare ballistic motion

**Question** What curve should an undisturbing measurement recover?

**Understanding target** Relate the nearest-step return amplitude in separation space to the Bessel curve J₀ at fixed scaled lag as L grows.

**Dependencies and connection** Use M02, M07, M11 and M12. With signal calibration and bare propagation established, a measured curve can be compared at matched gain.

[Model and walk](../science/model-and-walk.md)

### M14 · The complete benchmark

**Question** What must be held fixed when comparing detector spans?

**Understanding target** State the nearest-neighbor ring, stationary state, fixed positive gain and duration proportional to L, then identify the normalized raw covariance as the observable.

**Dependencies and connection** Combine M03, M09, M11 and M13. This closes the background by turning measurement and motion into a common comparison.

[Science overview](../science/README.md) · [Record readout](../science/record-readout.md)

## Narrative and innovation

### M15 · Adjacent-pair damping

**Question** Which combination of detector weights charges the first excursion away from density?

**Understanding target** Express d₁ as the summed discrete gradient energy of the coupling profiles divided by 2L and explain why a spatially constant component contributes zero.

**Dependencies and connection** Use M06, M08 and M12. The first departure from separation zero isolates a local cost.

[Model and walk](../science/model-and-walk.md) · [Locality threshold](../science/locality-threshold.md)

### M16 · Support as a boundary condition

**Question** How does restricting each detector to an arc constrain its gradients?

**Understanding target** Represent the nearest-gradient energy by a finite-interval Dirichlet Laplacian, including the differences from the first and last sites to the outside zeros.

**Dependencies and connection** Use M03 and M15. The two physical edges set the boundary conditions of the optimization.

[Locality threshold](../science/locality-threshold.md)

### M17 · Gain at fixed support

**Question** Why does improving long-wave gain force a minimum gradient energy?

**Understanding target** Apply weighted Cauchy–Schwarz with the inverse Dirichlet Laplacian to the Fourier overlap. Recover the span dependence in the bound d₁ ≥ 6κ/[ℓ(ℓ+1)(ℓ+2)].

**Dependencies and connection** Use M07, M08 and M16. This converts the local gradient problem into a lower bound at a stipulated record gain.

[Locality threshold](../science/locality-threshold.md)

### M18 · A saturating shape

**Question** What real profile makes the bound sharp as qℓ tends to zero?

**Understanding target** Solve the interval Poisson equation for a constant source to obtain the discrete parabola. Explain why translated copies produce an invariant array and allow exact Fourier gain calibration.

**Dependencies and connection** Use M16 and M17. This supplies a physical construction with the same cubic span dependence.

[Locality threshold](../science/locality-threshold.md) · [Worked example](WORKED_EXAMPLE.md)

### M19 · The finite-wave-number comparison

**Question** What changes when the target wave varies noticeably across the profile?

**Understanding target** Express the exact finite-q gradient optimum through the even cosine and odd sine overlaps with the inverse Dirichlet Laplacian. Connect the small-q limit to the parabola.

**Dependencies and connection** Use M17 and M18. The finite comparison checks the approximations behind the asymptotic design.

[Locality threshold](../science/locality-threshold.md) · [Verification](../verification/README.md)

### M20 · Damped path weights

**Question** Where does the local gradient cost enter the density correlation?

**Understanding target** Expand the return amplitude into ordered hops and explain how time spent at each separation enters its diagonal damping weight.

**Dependencies and connection** Use M12 and M15. The bound on one-body coherence enters the transport observable through dwell time along a return path.

[Locality threshold](../science/locality-threshold.md)

### M21 · The leading return

**Question** How does a two-hop excursion reveal the measured-versus-bare difference?

**Understanding target** Track departure from separation zero, one dwell at adjacent separation and return. Explain why damping suppresses a negative two-hop amplitude and produces a positive small-lag difference.

**Dependencies and connection** Use M15 and M20. The first nonconstant return isolates the effect of d₁ at a specified scaled lag.

[Locality threshold](../science/locality-threshold.md)

### M22 · Controlling longer returns

**Question** Why can longer paths not cancel the leading difference at a sufficiently small lag?

**Understanding target** Use the telescoping shift bound dᵣ ≤ r²d₁ and the factorial bound on ordered-hop volumes to control the higher-hop terms uniformly in size.

**Dependencies and connection** Use M20 and M21. This makes the small-lag diagnostic quantitative even when some separations are strongly damped.

[Locality threshold](../science/locality-threshold.md)

### M23 · Why subcritical spans fail

**Question** What happens when the available span grows slower than L to the one-third power?

**Understanding target** Combine the inverse-cubic damping bound with the ballistic duration to show divergence of d₁t. Explain why nonconstant return paths then vanish in the limit.

**Dependencies and connection** Use M14, M17 and M20. This connects the local meter constraint to a flat limiting correlation.

[Locality threshold](../science/locality-threshold.md)

### M24 · Why supercritical spans work

**Question** When can the detector retain the bare curve uniformly over bounded scaled lags?

**Understanding target** Use translated parabolic profiles to make d₁t vanish and control the sum over return paths. Identify the condition ℓ/L^(1/3) → ∞ for an allowed construction.

**Dependencies and connection** Use M18, M20 and M22. With M21–M23 this yields the two-sided threshold on allowable span.

[Locality threshold](../science/locality-threshold.md)

### M25 · The critical crossover

**Question** What curve remains when the allowable span is a fixed multiple of L to the one-third power?

**Understanding target** Derive the finite limiting damping proportional to squared separation for parabolic profiles, and relate it to a return amplitude on the infinite separation lattice.

**Dependencies and connection** Use M18, M20 and M24. This describes an attained crossover between the flat and bare curves.

[Locality threshold](../science/locality-threshold.md) · [Verification](../verification/README.md)

### M26 · A direct global probe

**Question** How much disturbance do physical cosine and sine couplings produce?

**Understanding target** Compute the damping from their two Fourier eigenvalues and connect the resulting inverse-square size correction to the return-path bound.

**Dependencies and connection** Use M08, M15 and M22. This supplies a calibrated large-support reference for the local array.

[Locality threshold](../science/locality-threshold.md) · [Worked example](WORKED_EXAMPLE.md)

### M27 · Spatial resources and classical output

**Question** How can many physical detectors yield just one retained Fourier current?

**Understanding target** Account separately for support, physical channel count, sum of squared couplings, mode gain and the number of retained currents.

**Dependencies and connection** Use M03, M08, M09 and M18. This explains why physically measuring a collective observable and summing site records have different backaction.

[Record readout](../science/record-readout.md) · [Worked example](WORKED_EXAMPLE.md)

### M28 · Sampling the covariance

**Question** How can positive-lag record correlations be estimated from realizable measurements?

**Understanding target** Use the product of disjoint finite-bin records and explain how stationary fourth moments give a variance bound uniform in L at fixed gain and bin width.

**Dependencies and connection** Use M10, M11 and M27. This turns the normalized correlation into an estimator while retaining the elapsed time per record.

[Record readout](../science/record-readout.md)

### M29 · What the verification compares

**Question** Which parts of the result can a finite calculation check?

**Understanding target** Connect direct finite operator evolution, the reduced separation walk and the span-dependent rates. Explain the different roles of finite validation and the asymptotic proof.

**Dependencies and connection** Use M12, M19 and M25. The calculations check the reduction and the approach to the limiting curves.

[Verification](../verification/README.md) · [Locality threshold](../science/locality-threshold.md)

### M30 · Full scientific conclusion

**Question** What does the detector-span threshold allow one to infer from a continuous record?

**Understanding target** State the sharp existence criterion, the matched-gain construction, the attained critical curve and the distinction between raw covariance and inverse reconstruction.

**Dependencies and connection** Combine M14 and M23–M29. This closes the narrative by tying the conclusion and physical resources back to the observation contract.

[Science overview](../science/README.md) · [Locality threshold](../science/locality-threshold.md) · [Related work](../references/RELATED_WORK.md)
