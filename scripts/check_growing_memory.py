#!/usr/bin/env python3
"""Exact grouped ranks and limiting excess heat for resonant Gibbs qubits."""

from fractions import Fraction
from math import ceil, exp, floor, fsum, log, pi, sqrt

from scipy.integrate import quad

GAP = log(2)


def finite_displacement(n: int, m: int) -> Fraction:
    """E[L-K-m] in gap units, assigning output level n to overflow ranks.

    The n convention gives a comparison statistic, not a physical choice of
    where to send failed inputs. All binomial counts and weights are exact.
    """
    if not 0 <= m <= n:
        raise ValueError("Require 0 <= m <= n")
    d = 1 << m
    # Each member of shell k has probability 2**(n-k)/(d*3**n).
    # Intersect the source and destination rank intervals monotonically.
    output_level = 0
    output_size = 1
    available = 1
    input_size = 1
    numerator = 0
    for k in range(n + 1):
        remaining = d * input_size
        while remaining:
            if output_level == n:
                take = remaining  # Includes overflow, all assigned n here.
            else:
                take = min(remaining, available)
                available -= take
            numerator += (take * (output_level-k-m)) << (n-k)
            remaining -= take
            if not available and output_level < n:
                output_size = output_size * (n-output_level) // (output_level+1)
                output_level += 1
                available = output_size
        input_size = input_size * (n-k) // (k+1)
    return Fraction(numerator, d * 3**n)


def penalty(x: float) -> float:
    """The periodic part of the within-shell average, in gap units."""
    t = x-floor(x)
    return 2-2**(1-t)-t


def limiting_excess(c: float) -> float:
    """Thermal units, integrating only the bounded periodic correction."""
    if c <= 0:
        raise ValueError("Choose c positive")
    smooth = 9*c*c/4
    mean = smooth/GAP
    sd = 3*c/(sqrt(2)*GAP)
    # Split at all derivative jumps in the ten-standard-deviation window.
    interior = [(k-mean)/sd
                for k in range(floor(mean-10*sd)+1,ceil(mean+10*sd))]
    points = [-10.] + interior + [10.]

    def integrand(z):
        return penalty(mean+sd*z) * exp(-z*z/2) / sqrt(2*pi)

    correction = fsum(quad(integrand, a, b, epsabs=1e-14)[0]
                      for a,b in zip(points,points[1:]))
    return smooth + GAP*correction


if __name__ == "__main__":
    print("c       smooth      limit       rank(1600)   rank(10000)")
    for c in (.25,.5,1.):
        finite = [GAP*float(finite_displacement(n, floor(c*sqrt(n))))
                  for n in (1600,10000)]
        print(f"{c:.2f}    {9*c*c/4:.8f}  {limiting_excess(c):.8f}  "
              f"{finite[0]:.8f}   {finite[1]:.8f}")
