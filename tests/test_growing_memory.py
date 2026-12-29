"""Independent controls for the resonant growing-memory limit."""

from fractions import Fraction
from itertools import product
from math import floor, log, sqrt
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_growing_memory import finite_displacement, limiting_excess, penalty


class GrowingMemory(unittest.TestCase):
    def test_explicit_sorted_labels(self):
        for n in range(1, 9):
            energies = sorted(map(sum, product((0,1), repeat=n)))
            for m in range(0, min(4,n)+1):
                d = 2**m
                value = 0
                for i,k in enumerate(energies):
                    for a in range(d):
                        rank = d*i+a
                        destination = energies[rank] if rank < len(energies) else n
                        value += (destination-k-m)*2**(n-k)
                self.assertEqual(Fraction(value,d*3**n), finite_displacement(n,m))

    def test_within_shell(self):
        # Average the raw rank comparison on a midpoint grid, no formula for f.
        resolution = 10000
        for y in (-1.9, -1., -.5, 0., .1, .5, 1.99, 4.7):
            upper = 0
            for k in range(resolution):
                u = (k+.5)/resolution
                upper += 1+u > 2*2**(floor(y)-y)
            observed = floor(y)+upper/resolution-y
            self.assertAlmostEqual(observed,penalty(y),delta=1/resolution)
        self.assertAlmostEqual(penalty(.5),1.5-sqrt(2))

    def test_quadrature_against_gaussian_tilt(self):
        # Integrate the ceiling mixture independently over full shells.
        from scipy.special import ndtr
        a = log(2)
        for c in (.125,.25,.5,1.):
            u = 9*c*c/4
            w = 3*c/sqrt(2)
            total = 0.
            for k in range(-70,75):
                def mass(mu):
                    return ndtr((a*(k+1)-mu)/w)-ndtr((a*k-mu)/w)
                # Multiplication by exp(-aV) changes the mean from u to -u.
                total += (k+2)*mass(u)-2**(k+1)*mass(-u)
            self.assertAlmostEqual(a*total, limiting_excess(c),delta=5e-10)
            self.assertGreater(limiting_excess(c),u)
