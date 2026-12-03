"""Reproduce finite checks of the continuous density-monitoring model."""

from __future__ import annotations

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import eigh, expm, solve_banded
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.special import j0, j1


def parabolic_profile(span: int) -> np.ndarray:
    sites = np.arange(1, span + 1, dtype=float)
    return sites * (span + 1 - sites) / 2


def matched_profile(size: int, shape: np.ndarray, gain: float, mode: int = 1) -> np.ndarray:
    profile = np.pad(shape, (0, size - len(shape)))
    return profile * np.sqrt(gain) / abs(np.fft.fft(profile)[mode])


def translated_damping(profile: np.ndarray, span: int) -> np.ndarray:
    """Half the squared difference between a profile and each circular translate."""
    shape = profile[:span]
    autocorrelation = np.zeros(len(profile))
    autocorrelation[:span] = np.correlate(shape, shape, mode="full")[span - 1 :]
    wrapped = np.roll(autocorrelation[::-1], 1)
    wrapped[0] = 0
    return autocorrelation[0] - autocorrelation - wrapped


def optimal_first_damping(span: int, q: float, gain: float) -> tuple[float, np.ndarray]:
    """Use the even and odd real Fourier directions for the Dirichlet inverse."""
    positions = np.arange(span) - (span - 1) / 2
    wave = np.column_stack([np.cos(q * positions), np.sin(q * positions)])
    laplacian = np.vstack([-np.ones(span), 2 * np.ones(span), -np.ones(span)])
    inverse_wave = solve_banded((1, 1), laplacian, wave)
    scores = np.sum(wave * inverse_wave, axis=0)
    winner = np.argmax(scores)
    return gain / (2 * scores[winner]), inverse_wave[:, winner]


def walk_return(
    damping: np.ndarray,
    lag: float,
    hopping: float,
    mode: int,
    radius: int | None = None,
) -> float:
    """Relative walk in units of v_q, with the exact wrap phase on a full ring."""
    size = len(damping)
    velocity = 4 * hopping * np.sin(np.pi * mode / size)
    if radius is None or 2 * radius + 1 >= size:
        forward = np.diag(np.full(size - 1, 0.5), -1)
        forward[0, -1] = 0.5 * (-1) ** mode
        generator = forward - forward.T - np.diag(damping / velocity)
        return float(expm(lag * generator)[0, 0])

    offsets = np.arange(-radius, radius + 1)
    forward = np.diag(np.full(2 * radius, 0.5), -1)
    generator = forward - forward.T - np.diag(damping[offsets % size] / velocity)
    return float(expm(lag * generator)[radius, radius])


def critical_return(beta: float, lag: float, radius: int) -> float:
    offsets = np.arange(-radius, radius + 1)
    forward = np.diag(np.full(2 * radius, 0.5), -1)
    generator = forward - forward.T - np.diag(beta * offsets**2)
    return float(expm(lag * generator)[radius, radius])


def annihilator(size: int, site: int) -> csr_matrix:
    basis = np.arange(1 << size)
    occupied = basis[(basis & (1 << site)) != 0]
    phases = [-1 if int(value).bit_count() % 2 else 1 for value in occupied % (1 << site)]
    return csr_matrix((phases, (occupied ^ (1 << site), occupied)), shape=(len(basis), len(basis)))


def direct_fock_return(profiles: np.ndarray, lag: float, hopping: float, mode: int) -> float:
    """Evaluate the Fock-space Lindblad generator with no Fourier block reduction."""
    size = profiles.shape[1]
    dimension = 1 << size
    lowering = [annihilator(size, site) for site in range(size)]
    density = np.array([(op.T @ op).diagonal() for op in lowering], dtype=float)
    hamiltonian = csr_matrix((dimension, dimension), dtype=float)
    for site, operator in enumerate(lowering):
        hop = operator.T @ lowering[(site + 1) % size]
        hamiltonian -= hopping * (hop + hop.T)

    meter_eigenvalues = profiles @ (density - 0.5)
    differences = meter_eigenvalues[:, :, None] - meter_eigenvalues[:, None, :]
    damping = 0.5 * np.sum(differences**2, axis=0)
    identity = eye(dimension, format="csr")
    commutator = kron(hamiltonian, identity, format="csr") - kron(identity, hamiltonian.T, format="csr")
    generator = 1j * commutator - csr_matrix(
        (damping.ravel(), (np.arange(dimension**2), np.arange(dimension**2))),
        shape=(dimension**2, dimension**2),
    )

    q = 2 * np.pi * mode / size
    wave = np.exp(1j * q * np.arange(size)) / np.sqrt(size)
    observable = np.diag(wave @ (density - 0.5)).ravel()
    velocity = 4 * hopping * np.sin(q / 2)
    evolved = expm_multiply(generator * lag / velocity, observable)
    return float(np.vdot(observable, evolved).real / np.vdot(observable, observable).real)


def check_fock_reduction(gain: float, hopping: float) -> None:
    checked = 0
    for size in (4, 5, 6):
        for mode in (1, 2) if size > 4 else (1,):
            for span in (1, 2, size - 1):
                profile = matched_profile(size, parabolic_profile(span), gain, mode)
                profiles = np.stack([np.roll(profile, site) for site in range(size)])
                gram = profiles.T @ profiles
                wave = np.exp(2j * np.pi * mode * np.arange(size) / size)
                damping = translated_damping(profile, span)
                assert_allclose(gram @ wave, gain * wave, atol=3e-13, rtol=0)
                assert_allclose(damping, 0.5 * np.sum((profiles[:, [0]] - profiles) ** 2, axis=0), atol=3e-13)
                for lag in (0.25, 0.94, 2.0):
                    expected = direct_fock_return(profiles, lag, hopping, mode)
                    assert_allclose(walk_return(damping, lag, hopping, mode), expected, atol=1e-11, rtol=0)
                    checked += 1
    print(f"Fock-space regression: {checked} direct Lindblad comparisons passed.")


def check_optimum_and_resources(gain: float) -> None:
    checked = 0
    for size in (12, 19, 32):
        q = 2 * np.pi / size
        for span in (1, 2, size // 4, size - 1):
            optimum, optimizer = optimal_first_damping(span, q, gain)
            delta = np.arange(span)[:, None] - np.arange(span)[None, :]
            laplacian = 2 * np.eye(span) - (abs(delta) == 1)
            ratio = eigh(np.cos(q * delta), laplacian, eigvals_only=True)[-1]
            assert_allclose(optimum, gain / (2 * ratio), atol=2e-12, rtol=2e-12)

            profile = matched_profile(size, optimizer, gain)
            damping = translated_damping(profile, span)
            lower_bound = 6 * gain / (span * (span + 1) * (span + 2))
            assert_allclose(damping[1], optimum, atol=2e-12, rtol=2e-12)
            assert damping[1] >= (1 - 1e-11) * lower_bound
            assert size * np.dot(profile, profile) >= (1 - 1e-11) * gain * size / span
            distance = np.minimum(np.arange(size), size - np.arange(size))
            assert np.all(damping <= distance**2 * damping[1] + 3e-12)

            if span <= size // 4:
                parabola = matched_profile(size, parabolic_profile(span), gain)
                assert translated_damping(parabola, span)[1] <= 2 * lower_bound + 1e-12
            checked += 1

    size, span = 12, 4
    box = matched_profile(size, np.ones(span), gain)
    local_meters = np.stack([np.roll(box, shift) for shift in range(size)])
    assert np.linalg.matrix_rank(local_meters, tol=1e-12) == size - span + 1
    q = 2 * np.pi / size
    phase = q * np.arange(size)
    global_meters = np.sqrt(2 * gain / size) * np.vstack([np.cos(phase), np.sin(phase)])
    assert np.linalg.matrix_rank(global_meters, tol=1e-12) == 2
    assert_allclose(np.sum(global_meters**2), 2 * gain, atol=1e-12)
    global_damping = 0.5 * np.sum((global_meters[:, [0]] - global_meters) ** 2, axis=0)
    assert_allclose(global_damping, 2 * gain / size * (1 - np.cos(phase)), atol=1e-12)
    print(f"Matched gain and resources: {checked} finite-q optima and both meter-count examples passed.")


def check_ballistic_scaling(gain: float, hopping: float) -> None:
    lag = 1.5
    radius = 16
    bare = j0(lag)
    beta = 3 * gain / (2 * np.pi * hopping)
    critical_limit = critical_return(beta, lag, radius)
    assert_allclose(critical_limit, critical_return(beta, lag, radius + 4), atol=2e-13, rtol=0)

    print(f"Scaled lag {lag:.1f}, bare return {bare:.8f}, critical limiting return {critical_limit:.8f}")
    print("     L      site  subcritical   critical  supercritical   global bias")
    rows = []
    global_coefficients = []
    for side in (5, 10, 20, 40):
        size = side**3
        phase = 2 * np.pi * np.arange(size) / size
        site = np.full(size, gain)
        site[0] = 0
        global_damping = 2 * gain / size * (1 - np.cos(phase))
        values = [walk_return(site, lag, hopping, 1, radius)]
        for span in (round(size**0.25), side, round(size**0.5)):
            normalized = matched_profile(size, parabolic_profile(span), gain)
            damping = translated_damping(normalized, span)
            values.append(walk_return(damping, lag, hopping, 1, radius))
            if span == side:
                velocity = 4 * hopping * np.sin(np.pi / size)
                r = np.arange(1, 5)
                assert_allclose(damping[r] / velocity, beta * r**2, rtol=0.8 if side == 5 else 0.5)
        global_bias = walk_return(global_damping, lag, hopping, 1, radius) - bare
        rows.append([*values, global_bias])
        global_coefficients.append(global_bias / (lag * global_damping[1] / (4 * hopping * np.sin(np.pi / size))))
        print(f"{size:6d}  {values[0]:.6f}     {values[1]:.6f}   {values[2]:.6f}       {values[3]:.6f}  {global_bias:12.5e}")

    values = np.array(rows)
    for column, limit in enumerate((1, 1, critical_limit, bare, 0)):
        errors = np.abs(values[:, column] - limit)
        assert np.all(np.diff(errors) < 0)
    assert abs(values[-1, 2] - bare) > 0.03
    assert abs(values[-1, 3] - bare) < 0.001
    assert_allclose(global_coefficients[-1], lag * j1(lag) / 6, atol=5e-5, rtol=0)
    print("Ballistic scaling: all five finite-size trends and the global-bias coefficient passed.")


def main() -> None:
    gain = 0.7
    hopping = 1.0
    check_fock_reduction(gain, hopping)
    check_optimum_and_resources(gain)
    check_ballistic_scaling(gain, hopping)


if __name__ == "__main__":
    main()
