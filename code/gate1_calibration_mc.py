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


def fit_calibration(x, y):
    """Exact IRLS logistic MLE for calibration slope (b) and CITL (ac)."""
    a, b = 0.0, 1.0
    for _ in range(25):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for xi, yi in zip(x, y):
            p = 1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, a + b * xi))))
            w, r = p * (1.0 - p), yi - p
            g0 += r
            g1 += r * xi
            h00 += w
            h01 += w * xi
            h11 += w * xi * xi
        det = h00 * h11 - h01 * h01
        da = (h11 * g0 - h01 * g1) / det
        db = (-h01 * g0 + h00 * g1) / det
        a += da
        b += db
        if abs(da) + abs(db) < 1e-9:
            break
    se_b = math.sqrt(h00 / (h00 * h11 - h01 * h01))

    ac = 0.0
    for _ in range(25):
        g = h = 0.0
        for xi, yi in zip(x, y):
            p = 1.0 / (1.0 + math.exp(-max(-20.0, min(20.0, ac + xi))))
            g += yi - p
            h += p * (1.0 - p)
        step = g / h
        ac += step
        if abs(step) < 1e-9:
            break
    return b, se_b, ac, 1.0 / math.sqrt(h)


def reproduce_gate1_mc(seed=20261218, R=2000, N_ext=200):
    random.seed(seed)
    z90 = 1.6448536
    res = []
    for _ in range(R):
        xs = [random.gauss(-0.52, 1.45) for _ in range(N_ext)]
        ys = [1 if random.random() < 1.0 / (1.0 + math.exp(-x)) else 0 for x in xs]
        res.append(fit_calibration(xs, ys))

    mean_se_slope = round(sum(r[1] for r in res) / R, 4)
    tost_slope = round(sum(1 for b, sb, _, _ in res if b - z90 * sb >= 0.5 and b + z90 * sb <= 1.5) / R, 3)
    mean_se_citl = round(sum(r[3] for r in res) / R, 4)
    tost_citl = round(sum(1 for _, _, c, sc in res if c - z90 * sc >= -0.5 and c + z90 * sc <= 0.5) / R, 3)

    print(
        f"mean_SE_slope: {mean_se_slope} "
        f"TOST_slope_[0.5,1.5]: {tost_slope} "
        f"mean_SE_CITL: {mean_se_citl} "
        f"TOST_CITL_[-0.5,0.5]: {tost_citl}"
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


def poly_roots_durand_kerner(coeffs, max_iter=500, tol=1e-14):
    """Find all complex roots of a monic polynomial via Durand-Kerner iteration."""
    deg = len(coeffs) - 1
    roots = [complex(0.4, 0.9) ** k for k in range(deg)]
    for _ in range(max_iter):
        max_delta = 0.0
        for i in range(deg):
            z = roots[i]
            val = coeffs[0]
            for c in coeffs[1:]:
                val = val * z + c
            denom = complex(1.0, 0.0)
            for j in range(deg):
                if i != j:
                    denom *= (z - roots[j])
            delta = val / denom
            roots[i] = z - delta
            max_delta = max(max_delta, abs(delta))
        if max_delta < tol:
            break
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
        f, _ = residual(x)
        if prev_x > 0 and prev_f * f <= 0:
            lo, hi = prev_x, x
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                fm, _ = residual(mid)
                if prev_f * fm <= 0:
                    hi = mid
                else:
                    lo = mid
                    prev_f = fm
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
