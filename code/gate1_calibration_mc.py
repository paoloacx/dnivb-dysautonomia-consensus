#!/usr/bin/env python3
"""
Numerical reproduction script for the DNIVB Consensus Research Draft:
1. Gate 1 External Validation Calibration TOST Assurance (Monte Carlo, N_ext=200, R=2000, seed=20261218)
2. 4D Dynamical Model (M3) Autonomous Equilibria in [0, 1]^4 and full 4x4 Jacobian eigenvalue analysis.

Scope disclaimer:
- This is a numerical reproduction script, NOT a formal mathematical proof.
- It does NOT prove global uniqueness of the three fixed points, Nagumo invariance
  (see lean/DnivbLemmas.lean for formal boundary subtangentiality proofs), or any
  biological/clinical/empirical validity.
Standard Python 3 library only (no external dependencies).
"""
import math
import random
import sys


def _expit(eta):
    """Numerically stable logistic function, without clipping the predictor."""
    if eta >= 0.0:
        return 1.0 / (1.0 + math.exp(-eta))
    exp_eta = math.exp(eta)
    return exp_eta / (1.0 + exp_eta)


def _validate_calibration_data(x, y):
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("Calibration requires at least three paired observations")
    if any(not math.isfinite(xi) for xi in x):
        raise ValueError("Calibration predictors must be finite")
    if any(yi not in (0, 1) for yi in y):
        raise ValueError("Calibration outcomes must be binary (0 or 1)")


def _calibration_score_hessian(x, y, a, b):
    g0 = g1 = h00 = h01 = h11 = 0.0
    for xi, yi in zip(x, y):
        p = _expit(a + b * xi)
        w, r = p * (1.0 - p), yi - p
        g0 += r
        g1 += r * xi
        h00 += w
        h01 += w * xi
        h11 += w * xi * xi
    return g0, g1, h00, h01, h11


def _checked_determinant(h00, h01, h11):
    det = h00 * h11 - h01 * h01
    scale = h00 * h11
    if (
        h00 <= 0.0
        or h11 <= 0.0
        or not math.isfinite(det)
        or det <= 1e-12 * scale
    ):
        raise ValueError("Singular or numerically unstable calibration Hessian")
    return det


def _citl_score_information(x, y, ac):
    g = h = 0.0
    for xi, yi in zip(x, y):
        p = _expit(ac + xi)
        g += yi - p
        h += p * (1.0 - p)
    return g, h


def fit_calibration(x, y, max_iter=100, tol=1e-10):
    """Fit logistic calibration slope (b) and CITL (ac) by Newton/IRLS.

    Wald standard errors are recomputed at the final estimates. Invalid or
    singular inputs (including some separated data) raise ValueError;
    non-convergence raises RuntimeError instead of returning a fit.
    """
    _validate_calibration_data(x, y)
    score_scale = max(1.0, sum(1.0 + abs(xi) for xi in x))

    a, b = 0.0, 1.0
    converged = False
    for _ in range(max_iter):
        g0, g1, h00, h01, h11 = _calibration_score_hessian(x, y, a, b)
        det = _checked_determinant(h00, h01, h11)
        da = (h11 * g0 - h01 * g1) / det
        db = (-h01 * g0 + h00 * g1) / det
        if not math.isfinite(da) or not math.isfinite(db):
            raise RuntimeError("Non-finite calibration update; possible separation")
        a += da
        b += db
        if abs(da) + abs(db) < tol:
            converged = True
            break
    if not converged:
        raise RuntimeError("Calibration IRLS did not converge; possible separation")

    g0, g1, h00, h01, h11 = _calibration_score_hessian(x, y, a, b)
    det = _checked_determinant(h00, h01, h11)
    if max(abs(g0), abs(g1)) > 1e-6 * score_scale:
        raise RuntimeError("Calibration score is not sufficiently close to zero")
    se_b = math.sqrt(h00 / det)

    ac = 0.0
    converged = False
    for _ in range(max_iter):
        g, h = _citl_score_information(x, y, ac)
        if h <= 1e-15 or not math.isfinite(h):
            raise ValueError("Singular or numerically unstable CITL information")
        step = g / h
        if not math.isfinite(step):
            raise RuntimeError("Non-finite CITL update; possible separation")
        ac += step
        if abs(step) < tol:
            converged = True
            break
    if not converged:
        raise RuntimeError("CITL IRLS did not converge; possible separation")

    g, h = _citl_score_information(x, y, ac)
    if h <= 1e-15 or not math.isfinite(h):
        raise ValueError("Singular or numerically unstable CITL information")
    if abs(g) > 1e-6 * score_scale:
        raise RuntimeError("CITL score is not sufficiently close to zero")
    return b, se_b, ac, 1.0 / math.sqrt(h)


def reproduce_gate1_mc(seed=20261218, R=2000, N_ext=200):
    if R <= 0 or N_ext < 3:
        raise ValueError("R must be positive and N_ext must be at least three")
    rng = random.Random(seed)
    z90 = 1.6448536
    res = []
    for replication in range(R):
        xs = [rng.gauss(-0.52, 1.45) for _ in range(N_ext)]
        ys = [1 if rng.random() < _expit(x) else 0 for x in xs]
        try:
            res.append(fit_calibration(xs, ys))
        except (ValueError, RuntimeError) as exc:
            raise RuntimeError(f"Calibration fit failed in replication {replication}") from exc

    slope_flags = [
        b - z90 * sb >= 0.5 and b + z90 * sb <= 1.5
        for b, sb, _, _ in res
    ]
    citl_flags = [
        c - z90 * sc >= -0.5 and c + z90 * sc <= 0.5
        for _, _, c, sc in res
    ]
    joint_flags = [s and c for s, c in zip(slope_flags, citl_flags)]

    mean_se_slope = round(sum(r[1] for r in res) / R, 4)
    tost_slope = round(sum(slope_flags) / R, 3)
    mean_se_citl = round(sum(r[3] for r in res) / R, 4)
    tost_citl = round(sum(citl_flags) / R, 3)
    joint_probability = sum(joint_flags) / R
    joint_mcse = math.sqrt(joint_probability * (1.0 - joint_probability) / R)
    mean_slope = round(sum(r[0] for r in res) / R, 4)
    mean_citl = round(sum(r[2] for r in res) / R, 4)

    print(
        f"mean_SE_slope: {mean_se_slope} "
        f"TOST_slope_[0.5,1.5]: {tost_slope} "
        f"mean_SE_CITL: {mean_se_citl} "
        f"TOST_CITL_[-0.5,0.5]: {tost_citl}"
    )
    print(
        f"TOST_joint_[slope,CITL]: {joint_probability:.4f} "
        f"MCSE_joint: {joint_mcse:.4f} "
        f"mean_slope: {mean_slope} "
        f"mean_CITL: {mean_citl}"
    )


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def charpoly_4x4(A):
    """Exact characteristic polynomial det(lambda*I - A) = lambda^4 + c3*lambda^3 + c2*lambda^2 + c1*lambda + c0
    via Faddeev-LeVerrier algorithm."""
    n = 4
    I = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    B = [[0.0] * n for _ in range(n)]
    coeffs = [1.0]
    for k in range(1, n + 1):
        AB = mat_mul(A, B) if k > 1 else A
        if k > 1:
            B = [[AB[i][j] + coeffs[-1] * I[i][j] for j in range(n)] for i in range(n)]
            M = mat_mul(A, B)
        else:
            B = [row[:] for row in I]
            M = A
        ck = -sum(M[i][i] for i in range(n)) / k
        coeffs.append(ck)
    return coeffs  # [1, c3, c2, c1, c0]


def _poly_eval_and_scale(coeffs, z):
    """Evaluate a polynomial and the scale used for its rounding-error bound."""
    deg = len(coeffs) - 1
    value = coeffs[0]
    for c in coeffs[1:]:
        value = value * z + c
    scale = sum(
        abs(c) * abs(z) ** (deg - i) for i, c in enumerate(coeffs)
    )
    return value, scale


def poly_roots_durand_kerner(coeffs, max_iter=500, tol=1e-14):
    """Find roots with step, machine-precision, and residual convergence checks."""
    deg = len(coeffs) - 1
    if deg < 1 or coeffs[0] != 1.0:
        raise ValueError("Expected a non-constant monic polynomial")
    roots = [complex(0.4, 0.9) ** k for k in range(deg)]
    converged = False
    eps = sys.float_info.epsilon
    for _ in range(max_iter):
        max_delta = 0.0
        for i in range(deg):
            z = roots[i]
            val, _ = _poly_eval_and_scale(coeffs, z)
            denom = complex(1.0, 0.0)
            for j in range(deg):
                if i != j:
                    denom *= (z - roots[j])
            if denom == 0.0:
                raise RuntimeError("Durand-Kerner encountered coincident iterates")
            delta = val / denom
            if not math.isfinite(delta.real) or not math.isfinite(delta.imag):
                raise RuntimeError("Durand-Kerner produced a non-finite update")
            roots[i] = z - delta
            max_delta = max(max_delta, abs(delta))

        root_scale = max(1.0, max(abs(z) for z in roots))
        delta_tol = max(tol, 64.0 * eps * root_scale)
        residual_ok = True
        for z in roots:
            val, scale = _poly_eval_and_scale(coeffs, z)
            if abs(val) > 64.0 * eps * max(1.0, scale):
                residual_ok = False
                break
        if max_delta <= delta_tol and residual_ok:
            converged = True
            break
    if not converged:
        raise RuntimeError("Durand-Kerner root finding did not converge")
    return sorted(roots, key=lambda r: r.real, reverse=True)


def m3_jacobian(state, tau=(2.0, 14.0, 28.0, 180.0), w13=0.50, w14=0.40, b2=0.65, w23=0.30, b3=0.55, w32=0.40, b4=0.85, K=0.22):
    """Exact 4x4 Jacobian matrix of autonomous M3 (T=0, S=0, u=0) at `state`."""
    x1, x2, _, _ = state
    dh = lambda z: (2.0 * K * K * z) / ((K * K + z * z) ** 2)
    t1, t2, t3, t4 = tau
    return [
        [-1.0 / t1, 0.0, w13 / t1, w14 / t1],
        [(b2 / t2) * dh(x1), -1.0 / t2, w23 / t2, 0.0],
        [(b3 / t3) * dh(x1), w32 / t3, -1.0 / t3, 0.0],
        [0.0, (b4 / t4) * dh(x2), 0.0, -1.0 / t4],
    ]


def reproduce_m3_equilibria_and_jacobian():
    """Numerically locate autonomous fixed points of M3 on [0, 1]^4 and compute all 4 Jacobian eigenvalues."""
    w13, w14 = 0.50, 0.40
    b2, w23 = 0.65, 0.30
    b3, w32 = 0.55, 0.40
    b4 = 0.85
    K = 0.22

    def residual(x1):
        h2 = b2 * x1 * x1 / (K * K + x1 * x1)
        h3 = b3 * x1 * x1 / (K * K + x1 * x1)
        det = 1.0 - w23 * w32
        x2 = (h2 + w23 * h3) / det
        x3 = (w32 * h2 + h3) / det
        x4 = b4 * x2 * x2 / (K * K + x2 * x2)
        return (w13 * x3 + w14 * x4) - x1, (x1, x2, x3, x4)

    equilibria = [(0.0, 0.0, 0.0, 0.0)]
    prev_x = 0.0
    prev_f, _ = residual(0.0)
    for i in range(1, 10001):
        x = i / 10000.0
        f, st_at_x = residual(x)
        if f == 0.0:
            equilibria.append(st_at_x)
        elif prev_x > 0 and prev_f != 0.0 and prev_f * f < 0:
            lo, hi = prev_x, x
            f_lo = prev_f
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                fm, _ = residual(mid)
                if fm == 0.0:
                    lo = hi = mid
                    break
                if f_lo * fm < 0:
                    hi = mid
                else:
                    lo = mid
                    f_lo = fm
            _, st = residual(0.5 * (lo + hi))
            equilibria.append(st)
        prev_x, prev_f = x, f

    print("M3 Autonomous Equilibria in [0, 1]^4 (4x4 Jacobian eigenvalues):")
    for st in equilibria:
        J = m3_jacobian(st)
        eigs = poly_roots_durand_kerner(charpoly_4x4(J))
        n_pos = sum(1 for e in eigs if e.real > 1e-12)
        n_neg = sum(1 for e in eigs if e.real < -1e-12)
        if n_neg == 4:
            label = "Locally asymptotically stable"
        elif n_pos >= 1 and n_neg >= 1:
            label = f"Unstable saddle ({n_pos} pos, {n_neg} neg)"
        else:
            label = "Non-hyperbolic / unclassified"
        eig_str = ", ".join(
            f"{e.real:+.5f}" if abs(e.imag) < 1e-9 else f"{e.real:+.5f}{e.imag:+.5f}i"
            for e in eigs
        )
        print(f"  ({st[0]:.4f}, {st[1]:.4f}, {st[2]:.4f}, {st[3]:.4f}) -> {label} | eigs: [{eig_str}]")


if __name__ == "__main__":
    reproduce_gate1_mc()
    reproduce_m3_equilibria_and_jacobian()
