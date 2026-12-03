#!/usr/bin/env python3
"""Check the critical accuracy–heat frontier and a partial-reset resonance."""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from math import ceil, exp, floor, log, pi, sqrt

import numpy as np
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from scipy.special import expit, log_ndtr, logsumexp

from check_critical_heat import finite_rank_sort


def limiting_point(alpha: float, dimension: int, scale: float,
                   penalty: float) -> tuple[float, float]:
    """Return (population error, beta heat) by one-period quadrature."""
    occupation = expit(-alpha)
    variance = 2 * occupation * (1 - occupation) * scale
    sigma = sqrt(variance)
    shells = np.arange(-ceil(36 / alpha), ceil(1 + alpha * variance + 12 * sigma) + 1)
    log_weights = alpha * shells
    log_other_labels = log(dimension - 1)
    log_gaussian_normalizer = log(2 * pi * variance) / 2

    def log_counts(u: float) -> tuple[float, float]:
        period = floor(u)
        offsets = (u - period - shells) / sigma
        log_count = logsumexp(log_weights + log_ndtr(offsets))
        log_derivative = logsumexp(log_weights - offsets**2 / 2) - log_gaussian_normalizer
        return alpha * period + log_count, alpha * period + log_derivative

    def integrand(u: float) -> np.ndarray:
        log_count, log_derivative = log_counts(u)
        target = log(dimension) + log_count

        def effective_count(offset: float) -> float:
            target_count = log_counts(u + offset)[0]
            other_count = log_other_labels + log_counts(u + offset - penalty)[0]
            return np.logaddexp(target_count, other_count) - target

        shift = brentq(effective_count, -1e-10, penalty + 1e-10, xtol=1e-12)
        target_density = log_counts(u + shift)[1]
        other_density = log_other_labels + log_counts(u + shift - penalty)[1]
        failure = expit(other_density - target_density)
        folded_gibbs = exp(log_derivative - alpha * u - alpha**2 * variance / 2)
        return folded_gibbs * np.array([1, failure, shift])

    (mass, error, displacement), _ = quad_vec(integrand, 0, 1, epsabs=2e-10, epsrel=2e-10)
    if abs(mass - 1) > 1e-9:
        raise AssertionError(f"The folded Gibbs measure has mass {mass}")
    return float(error), alpha * float(displacement - penalty * error)


def check_exact_one_pair() -> Fraction:
    """Enumerate every permutation for one pair, using exact integer weights."""
    # Here Delta = 3 energy units, the gaps are 2 and 4, and the penalty is 2.
    # The Gibbs ratio per energy unit is 1/2, so the weights can be integers.
    bath_energies = (0, 2, 4, 6)
    input_weights = [2 ** (6 - energy) for energy in bath_energies for _ in range(2)]
    old_energy = [energy for energy in bath_energies for _ in range(2)]
    effective_energies = [energy + penalty for energy in bath_energies for penalty in (0, 2)]

    def energy_of(order: tuple[int, ...] | list[int]) -> int:
        return sum(weight * energy for weight, energy in zip(input_weights, order, strict=True))

    optimum = min(energy_of(order) for order in permutations(effective_energies))
    if energy_of(sorted(effective_energies)) != optimum:
        raise AssertionError("Exhaustive finite optimum disagrees with the sorted objective")
    objective = Fraction(optimum - energy_of(old_energy), 3 * sum(input_weights))

    alpha = 3 * log(2)
    penalty = 2 / 3
    heat, error = finite_rank_sort(1, alpha, 2, 1 / 9, penalty)
    if abs(heat / alpha + penalty * error - float(objective)) > 1e-12:
        raise AssertionError("Grouped rank sort disagrees with exact one-pair enumeration")
    return objective


def check_thermal_buckets() -> Fraction:
    """Exercise greedy load balancing with exact Gibbs weights for six qubits."""
    one_pair_weights = (64, 16, 4, 1)
    atoms = [a * b * c for a in one_pair_weights for b in one_pair_weights for c in one_pair_weights]
    buckets = [0, 0, 0, 0]
    for probability_weight in atoms:
        index = min(range(len(buckets)), key=buckets.__getitem__)
        buckets[index] += probability_weight
        if max(buckets) - min(buckets) > max(atoms):
            raise AssertionError("The bucket spread exceeded the heaviest atom")
    normalizer = sum(atoms)
    variation = sum(abs(Fraction(weight, normalizer) - Fraction(1, 4)) for weight in buckets) / 2
    if variation > 2 * Fraction(max(atoms), normalizer):
        raise AssertionError("The Gibbs bucket weights exceeded their variation bound")
    return variation


def main() -> None:
    print(f"Exact one-pair optimum Q/Delta + lambda * error = {check_exact_one_pair()}")
    print(f"Exact three-pair control-bucket total variation = {check_thermal_buckets()}")

    phi = (1 + sqrt(5)) / 2
    resonant_alpha = log(phi)
    resonant_error = 1 / (1 + phi**3)
    resonant_heat = resonant_alpha * (1 - 3 * resonant_error)
    mixed_entropy = -(1 - resonant_error) * log(1 - resonant_error) - resonant_error * log(resonant_error)
    if abs(resonant_heat - (log(2) - mixed_entropy)) > 1e-13:
        raise AssertionError("The partial-reset benchmark does not attain the entropy-decrease heat")

    print("case      pairs      error         beta Q")
    for name, alpha, scale, penalty in (("resonant", resonant_alpha, 0.05, 3.0),
                                        ("generic", 1.0, 0.05, 0.7)):
        error, heat = limiting_point(alpha, 2, scale, penalty)
        if name == "resonant" and max(abs(error - resonant_error), abs(heat - resonant_heat)) > 1e-9:
            raise AssertionError("Quadrature disagrees with the exact partial-reset resonance")
        print(f"{name:8s}  limit  {error:.9f}   {heat:.9f}")
        for pairs in (24, 96, 256):
            finite_heat, finite_error = finite_rank_sort(pairs, alpha, 2, scale, penalty)
            print(f"{name:8s}  {pairs:5d}  {finite_error:.9f}   {finite_heat:.9f}")
        if max(abs(finite_error - error), abs(finite_heat - heat)) > 0.01:
            raise AssertionError(f"Largest finite bath disagrees with the {name} limiting point")


if __name__ == "__main__":
    main()
