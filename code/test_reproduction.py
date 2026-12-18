#!/usr/bin/env python3
"""Regression tests with independently derived expectations for the DNIVB script."""

import importlib.util
import math
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "dnivb_reproduction", ROOT / "code" / "gate1_calibration_mc.py"
)
DNIVB = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DNIVB)

DGP_SPEC = importlib.util.spec_from_file_location(
    "dnivb_dgp_metrics", ROOT / "code" / "dgp_metrics.py"
)
DGP = importlib.util.module_from_spec(DGP_SPEC)
DGP_SPEC.loader.exec_module(DGP)

STATS_SPEC = importlib.util.spec_from_file_location(
    "dnivb_statistical_checks", ROOT / "code" / "statistical_checks.py"
)
STATS = importlib.util.module_from_spec(STATS_SPEC)
STATS_SPEC.loader.exec_module(STATS)

SENSITIVITY_SPEC = importlib.util.spec_from_file_location(
    "dnivb_m3_sensitivity", ROOT / "code" / "m3_sensitivity.py"
)
SENSITIVITY = importlib.util.module_from_spec(SENSITIVITY_SPEC)
SENSITIVITY_SPEC.loader.exec_module(SENSITIVITY)


class CalibrationTests(unittest.TestCase):
    def test_closed_form_grouped_logistic_fit(self):
        # With ten observations at x=-1 and ten at x=+1, the group proportions
        # are 0.2 and 0.8. The independent MLE is b=log(4), a=0. At the MLE,
        # h01=0 and h00=h11=3.2, so SE(b)=sqrt(3.2/3.2^2)=sqrt(5/16).
        x = [-1.0] * 10 + [1.0] * 10
        y = [1] * 2 + [0] * 8 + [1] * 8 + [0] * 2
        b, se_b, ac, se_ac = DNIVB.fit_calibration(x, y)

        self.assertAlmostEqual(b, math.log(4.0), places=9)
        self.assertAlmostEqual(se_b, math.sqrt(5.0 / 16.0), places=9)
        self.assertAlmostEqual(ac, 0.0, places=9)
        p = 1.0 / (1.0 + math.exp(-1.0))
        self.assertAlmostEqual(se_ac, 1.0 / math.sqrt(20.0 * p * (1.0 - p)), places=9)

    def test_constant_predictor_is_rejected(self):
        with self.assertRaises(ValueError):
            DNIVB.fit_calibration([1.0] * 6, [0, 1, 0, 1, 0, 1])

    def test_complete_separation_is_not_returned_as_a_fit(self):
        with self.assertRaises((ValueError, RuntimeError)):
            DNIVB.fit_calibration(
                [-2.0, -1.0, -0.5, 0.5, 1.0, 2.0],
                [0, 0, 0, 1, 1, 1],
            )

    def test_non_binary_outcome_is_rejected(self):
        with self.assertRaises(ValueError):
            DNIVB.fit_calibration([-1.0, 0.0, 1.0], [0, 2, 1])


class PolynomialTests(unittest.TestCase):
    def test_characteristic_polynomial_of_diagonal_matrix(self):
        matrix = [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, 2.0, 0.0, 0.0],
            [0.0, 0.0, 3.0, 0.0],
            [0.0, 0.0, 0.0, 4.0],
        ]
        # det(lambda*I-A) = (lambda-1)(lambda-2)(lambda-3)(lambda-4).
        expected = [1.0, -10.0, 35.0, -50.0, 24.0]
        actual = DNIVB.charpoly_4x4(matrix)
        for observed, reference in zip(actual, expected):
            self.assertAlmostEqual(observed, reference, places=10)

    def test_durand_kerner_recovers_known_roots(self):
        roots = DNIVB.poly_roots_durand_kerner([1.0, -10.0, 35.0, -50.0, 24.0])
        self.assertEqual(len(roots), 4)
        for observed, reference in zip(roots, [4.0, 3.0, 2.0, 1.0]):
            self.assertAlmostEqual(observed.real, reference, places=8)
            self.assertAlmostEqual(observed.imag, 0.0, places=8)

    def test_root_finder_reports_non_convergence(self):
        with self.assertRaises(RuntimeError):
            DNIVB.poly_roots_durand_kerner(
                [1.0, -10.0, 35.0, -50.0, 24.0], max_iter=1
            )


class JacobianTests(unittest.TestCase):
    def test_m3_jacobian_matches_central_finite_differences(self):
        state = [0.31, 0.47, 0.29, 0.52]
        tau = (2.0, 14.0, 28.0, 180.0)
        w13, w14 = 0.50, 0.40
        b2, w23 = 0.65, 0.30
        b3, w32 = 0.55, 0.40
        b4, K = 0.85, 0.22

        def hill(z):
            return z * z / (K * K + z * z)

        def field(s):
            x1, x2, x3, x4 = s
            return [
                (-x1 + w13 * x3 + w14 * x4) / tau[0],
                (b2 * hill(x1) + w23 * x3 - x2) / tau[1],
                (b3 * hill(x1) + w32 * x2 - x3) / tau[2],
                (b4 * hill(x2) - x4) / tau[3],
            ]

        analytic = DNIVB.m3_jacobian(state)
        epsilon = 1e-6
        for column in range(4):
            plus = state[:]
            minus = state[:]
            plus[column] += epsilon
            minus[column] -= epsilon
            f_plus = field(plus)
            f_minus = field(minus)
            for row in range(4):
                numerical = (f_plus[row] - f_minus[row]) / (2.0 * epsilon)
                self.assertAlmostEqual(analytic[row][column], numerical, places=7)


class QuadratureTests(unittest.TestCase):
    def test_simpson_integrates_cubic_exactly(self):
        intervals = 100
        values = [(i / intervals) ** 3 for i in range(intervals + 1)]
        self.assertAlmostEqual(
            DGP.simpson_values(values, 1.0 / intervals), 0.25, places=12
        )

    def test_dgp_metrics_match_independent_reference(self):
        prevalence, auc = DGP.compute_dgp_metrics(intervals=10000)
        self.assertAlmostEqual(prevalence, 0.4075474864, places=9)
        self.assertAlmostEqual(auc, 0.807137188, places=6)


class StatisticalCheckTests(unittest.TestCase):
    def test_wilson_intervals_match_independent_reference(self):
        lower48, upper48 = STATS.wilson_interval(48, 50)
        lower47, _ = STATS.wilson_interval(47, 50)
        self.assertAlmostEqual(lower48, 0.8653990931, places=9)
        self.assertAlmostEqual(upper48, 0.9889611157, places=9)
        self.assertAlmostEqual(lower47, 0.8378290831, places=9)

    def test_normal_power_matches_independent_reference(self):
        self.assertAlmostEqual(
            STATS.normal_power(0.0125, 1.458, 6.0), 0.9471170520, places=9
        )
        self.assertAlmostEqual(
            STATS.two_proportion_power(40, 40, 0.80, 0.45),
            0.9139574254,
            places=9,
        )

    def test_noncentral_t_matches_independent_reference(self):
        critical = STATS.student_t_critical(63)
        self.assertAlmostEqual(critical, 1.99834054, places=7)
        standard_error = 11.5 * math.sqrt(2.0 / 35.0)
        power = STATS.noncentral_t_power(63, critical, 8.0 / standard_error)
        self.assertAlmostEqual(power, 0.81740800, places=6)


class SensitivityTests(unittest.TestCase):
    def test_base_case_matches_original_reproduction(self):
        params = SENSITIVITY.BASE_PARAMS
        equilibria = SENSITIVITY.find_equilibria(params)
        self.assertEqual(len(equilibria), 3)
        chronic = max(equilibria, key=lambda state: state[0])
        expected = (0.7417, 0.8512, 0.8460, 0.7968)
        for observed, reference in zip(chronic, expected):
            self.assertAlmostEqual(observed, reference, places=4)
        original = DNIVB.m3_jacobian(chronic)
        distinct = SENSITIVITY.m3_jacobian(chronic, params)
        for row in range(4):
            for column in range(4):
                self.assertAlmostEqual(
                    original[row][column], distinct[row][column], places=12
                )

    def test_distinct_k_jacobian_matches_finite_differences(self):
        params = dict(SENSITIVITY.BASE_PARAMS)
        params.update({"K2": 0.19, "K3": 0.27, "K4": 0.33})
        state = [0.31, 0.47, 0.29, 0.52]

        def field(s):
            x1, x2, x3, x4 = s
            h2 = params["b2"] * x1 * x1 / (params["K2"] ** 2 + x1 * x1)
            h3 = params["b3"] * x1 * x1 / (params["K3"] ** 2 + x1 * x1)
            h4 = params["b4"] * x2 * x2 / (params["K4"] ** 2 + x2 * x2)
            t1, t2, t3, t4 = params["tau"]
            return [
                (-x1 + params["w13"] * x3 + params["w14"] * x4) / t1,
                (h2 + params["w23"] * x3 - x2) / t2,
                (h3 + params["w32"] * x2 - x3) / t3,
                (h4 - x4) / t4,
            ]

        analytic = SENSITIVITY.m3_jacobian(state, params)
        epsilon = 1e-6
        for column in range(4):
            plus = state[:]
            minus = state[:]
            plus[column] += epsilon
            minus[column] -= epsilon
            f_plus = field(plus)
            f_minus = field(minus)
            for row in range(4):
                numerical = (f_plus[row] - f_minus[row]) / (2.0 * epsilon)
                self.assertAlmostEqual(analytic[row][column], numerical, places=7)

    def test_capacity_violations_are_detected(self):
        params = dict(SENSITIVITY.BASE_PARAMS)
        params["b4"] *= 1.2
        self.assertIn("c40+b4>1", SENSITIVITY.capacity_violations(params))

    def test_tau_perturbation_preserves_equilibria(self):
        changed = SENSITIVITY.perturbed_params("tau4", 1.2)
        baseline_states = SENSITIVITY.find_equilibria(SENSITIVITY.BASE_PARAMS)
        changed_states = SENSITIVITY.find_equilibria(changed)
        self.assertEqual(len(baseline_states), len(changed_states))
        for baseline, perturbed in zip(baseline_states, changed_states):
            for left, right in zip(baseline, perturbed):
                self.assertAlmostEqual(left, right, places=10)

    def test_grid_aligned_root_is_not_double_counted(self):
        # With w13=1, w14=0, w23=w32=0, b3=1, K3=0.5, residual(x1) = x1^2/(0.25+x1^2) - x1,
        # which vanishes on (0, 1] only at x1 = 0.5 (an exact node when grid_steps=10),
        # wait: at x1=0.5, residual = 0.5 - 0.5 = 0 (tangent root). For a transverse crossing
        # hitting x1 = 0.5 exactly: set K3=0.3, b3=(0.09+0.25)/0.25 * 0.5 = 0.68, w13=1.0.
        params = dict(SENSITIVITY.BASE_PARAMS)
        params.update({
            "w13": 1.0, "w14": 0.0, "w23": 0.0, "w32": 0.0,
            "b2": 0.5, "b3": 0.68, "b4": 0.5,
            "K2": 0.3, "K3": 0.3, "K4": 0.3,
        })
        f_at_half, _ = SENSITIVITY.m3_residual(0.5, params)
        self.assertAlmostEqual(f_at_half, 0.0, places=15)
        equilibria = SENSITIVITY.find_equilibria(params, grid_steps=10)
        half_roots = [st for st in equilibria if abs(st[0] - 0.5) < 1e-9]
        self.assertEqual(len(half_roots), 1)


if __name__ == "__main__":
    unittest.main()
