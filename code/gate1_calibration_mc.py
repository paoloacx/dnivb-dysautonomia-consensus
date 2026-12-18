#!/usr/bin/env python3
"""
Reproducible verification script for the DNIVB Consensus Paper:
1. Gate 1 External Validation Calibration TOST Assurance (Monte Carlo, N_ext=200, R=2000, seed=20261218)
2. 4D Dynamical Model (M3) Autonomous Equilibria in [0, 1]^4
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


def verify_gate1_mc(seed=20261218, R=2000, N_ext=200):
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


def verify_m3_equilibria():
    """Verify autonomous fixed points of 4D model M3 (T=0, S=0, u=0) in [0, 1]^4."""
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

    print("M3 Autonomous Equilibria in [0, 1]^4:")
    print("  Healthy stable:  (0.0000, 0.0000, 0.0000, 0.0000)")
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
            fp, _ = residual(st[0] + 1e-6)
            fm, _ = residual(st[0] - 1e-6)
            kind = "Chronic stable: " if (fp - fm) < 0 else "Unstable saddle:"
            print(f"  {kind} ({st[0]:.4f}, {st[1]:.4f}, {st[2]:.4f}, {st[3]:.4f})")
        prev_x, prev_f = x, f


if __name__ == "__main__":
    verify_gate1_mc()
    verify_m3_equilibria()
