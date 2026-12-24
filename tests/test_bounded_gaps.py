"""Finite checks for reversible erasure with heterogeneous thermal qubits."""

from cmath import exp as phase_exp
from fractions import Fraction
from itertools import permutations, product
from math import exp, fsum, log, prod, tau
import unittest


def basis(row):
    """Return all bit strings with no grouping of degenerate energies."""
    return list(product((0, 1), repeat=len(row)))


def spectrum_distance(odds, d):
    """Gaps are logs of rational ground/excited odds. Work in exact fractions."""
    weights = [Fraction(1, prod(x**bit for x, bit in zip(odds, bits)))
               for bits in basis(odds)]
    bath = sorted((w / sum(weights) for w in weights), reverse=True)
    initial = [w / d for w in bath for _ in range(d)]
    target = bath + [0] * ((d - 1) * len(bath))
    ordered = sum(abs(a - b) for a, b in zip(initial, target))

    # Count above each distinct threshold directly from product probabilities.
    raw = [prod(Fraction(1 if bit else x, x + 1) for x, bit in zip(odds, bits))
           for bits in basis(odds)]
    levels = sorted({0, *raw, *(w / d for w in raw)})
    integral = sum((hi - lo) * abs(sum(w >= hi for w in raw)
                                   - d * sum(w >= d * hi for w in raw))
                   for lo, hi in zip(levels, levels[1:]))
    return ordered, integral


class BoundedGapChecks(unittest.TestCase):
    def test_independent_matching(self):
        # Labelled joint output slots, including four zero-probability slots.
        # At denominator 24 the mixed input duplicates each bath numerator.
        initial = (6, 3, 2, 1) * 2
        targets = (12, 6, 4, 2, 0, 0, 0, 0)
        minimum = min(sum(abs(a - b) for a, b in zip(initial, candidate))
                      for candidate in permutations(targets))
        self.assertEqual(Fraction(minimum, 24), Fraction(7, 12))
        self.assertEqual(spectrum_distance((2, 3), 2), (Fraction(7, 12),) * 2)

    def test_layer_integral_with_ties_and_zero_gaps(self):
        self.assertEqual(spectrum_distance((2, 3, 3, 5), 3), (Fraction(49, 72),) * 2)
        for odds in ((1, 1, 1), (1, 2, 2, 4), (1, 3, 5, 15), (2, 3, 6, 7)):
            for d in (2, 3, 5):
                with self.subTest(odds=odds, d=d):
                    ordered, integral = spectrum_distance(odds, d)
                    self.assertEqual(ordered, integral)

    def test_crossing_weights_and_integrated_growth(self):
        # Integer gaps make integration of the step function exact.
        for row in ((0, 1, 3), (0, 0, 1, 1, 2), (1, 2, 5, 9),
                    (0, 0, 0, 10, 3, 2), (0, 0, 0)):
            levels = {z: sum(x * bit for x, bit in zip(row, z)) for z in basis(row)}
            volume = {u: sum(e <= u for e in levels.values()) for u in range(sum(row) + 1)}
            crossings = []
            for v in volume:
                inside = {z for z, e in levels.items() if e <= v}
                outgoing = sum(x for z in inside for j, x in enumerate(row)
                               if z[:j] + (1 - z[j],) + z[j + 1:] not in inside)
                self.assertEqual(outgoing, sum(sum(row) - 2 * levels[z] for z in inside))
                crossings.append(outgoing)
            for u in volume:
                for end in range(u + 1, sum(row) // 2 + 1):
                    area = sum(crossings[u:end])
                    self.assertGreaterEqual(area, (sum(row) - 2 * end) * (end - u) * volume[u])
                    upper = min(sum(row), end + max(row))
                    self.assertLessEqual(area, sum(x * x for x in row) * volume[upper])

    def test_ragged_permutation_and_tail_scale(self):
        # Unequal gaps, degeneracies, and an incomplete last group of d labels.
        gaps = (0.0, 0.125, 0.125, 0.5, 2.0)
        d = 3
        energies = sorted(fsum(bit * x for bit, x in zip(z, gaps)) for z in basis(gaps))
        size = len(energies)
        zsum = fsum(exp(-e) for e in energies)
        weights = [exp(-e) / (zsum * d) for e in energies for _ in range(d)]
        target = [exp(-e) / zsum for e in energies] + [0.0] * ((d - 1) * size)
        order = list(range(size)) + list(reversed(range(size, d * size)))
        self.assertEqual(sorted(order), list(range(d * size)))
        contributions = []
        for i in range(size):
            h = energies[order[i] % size] - energies[i // d]
            contributions.append(weights[i] * abs(1 - exp(log(d) - h)))
        distance = fsum(abs(a - b) for a, b in zip(weights, target))
        self.assertAlmostEqual(fsum(contributions + weights[size:]), distance, places=13)
        density_moment = d * size * fsum(w * w for w in weights)
        self.assertLessEqual(density_moment, exp(fsum(x * x for x in gaps) / 4))

    def test_frequency_product_and_moving_peak(self):
        row = (0.0, 0.001, 0.2, 0.2, 1.4)
        energies = [sum(bit * x for bit, x in zip(z, row)) for z in basis(row)]
        zsum = fsum(exp(-e) for e in energies)
        for t in (-tau, -0.1, 0.0, 0.7, 9.5):
            exact_sum = sum(phase_exp((-1 + 1j * t) * e) for e in energies) / zsum
            factors = prod((exp(x) + phase_exp(1j * t * x)) / (1 + exp(x)) for x in row)
            self.assertLess(abs(exact_sum - factors), 1e-13)
        for n in (256, 4096):
            x = 1 + n ** (-0.25)
            fixed = abs((exp(x) + phase_exp(1j * tau * x)) / (1 + exp(x))) ** n
            moving = abs((exp(x) + phase_exp(1j * (tau / x) * x)) / (1 + exp(x))) ** n
            self.assertLess(fixed, 1e-14)
            self.assertAlmostEqual(moving, 1.0, places=11)
            self.assertGreater(abs(1 - phase_exp(1j * (tau / x) * log(2))), 1.0)


if __name__ == "__main__":
    unittest.main()
