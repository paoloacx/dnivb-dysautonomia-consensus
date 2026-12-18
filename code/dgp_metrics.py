#!/usr/bin/env python3
"""Deterministic quadrature for the Gate 1 data-generating process.

The model is X ~ Normal(-0.52, 1.45^2), p = logistic(X), and
Y ~ Bernoulli(p). Standard Python library only. This computes model-implied
quantities; it does not use or validate empirical patient data.
"""

import math


MU = -0.52
SIGMA = 1.45


def _expit(value):
    if value >= 0.0:
        return 1.0 / (1.0 + math.exp(-value))
    exp_value = math.exp(value)
    return exp_value / (1.0 + exp_value)


def simpson_values(values, dx):
    """Integrate equally spaced samples with composite Simpson's rule."""
    intervals = len(values) - 1
    if intervals <= 0 or intervals % 2:
        raise ValueError("Simpson integration requires a positive even interval count")
    odd_sum = sum(values[i] for i in range(1, intervals, 2))
    even_sum = sum(values[i] for i in range(2, intervals, 2))
    return dx * (values[0] + values[-1] + 4.0 * odd_sum + 2.0 * even_sum) / 3.0


def compute_dgp_metrics(intervals=100000, tail_sd=12.0):
    """Return model-implied prevalence and AUC by deterministic quadrature."""
    if intervals <= 0 or intervals % 2:
        raise ValueError("intervals must be a positive even integer")
    if tail_sd <= 0.0:
        raise ValueError("tail_sd must be positive")

    lower = MU - tail_sd * SIGMA
    upper = MU + tail_sd * SIGMA
    dx = (upper - lower) / intervals
    xs = [lower + i * dx for i in range(intervals + 1)]
    densities = [
        math.exp(-0.5 * ((x - MU) / SIGMA) ** 2)
        / (SIGMA * math.sqrt(2.0 * math.pi))
        for x in xs
    ]
    probabilities = [_expit(x) for x in xs]

    prevalence = simpson_values(
        [density * p for density, p in zip(densities, probabilities)], dx
    )
    if not 0.0 < prevalence < 1.0:
        raise RuntimeError("Quadrature produced an invalid prevalence")

    f1 = [density * p / prevalence for density, p in zip(densities, probabilities)]
    f0 = [
        density * (1.0 - p) / (1.0 - prevalence)
        for density, p in zip(densities, probabilities)
    ]

    # F0 is the CDF among Y=0. Trapezoidal accumulation avoids a rectangular
    # integration bias; Simpson integration is then used for the final AUC.
    cdf0 = [0.0]
    for i in range(1, len(xs)):
        cdf0.append(cdf0[-1] + 0.5 * (f0[i - 1] + f0[i]) * dx)
    auc = simpson_values([cdf * density for cdf, density in zip(cdf0, f1)], dx)
    return prevalence, auc


def main():
    intervals = 100000
    tail_sd = 12.0
    prevalence, auc = compute_dgp_metrics(intervals=intervals, tail_sd=tail_sd)
    print(
        f"DGP_Simpson_intervals: {intervals} tail_sd: {tail_sd:g} "
        f"prevalence: {prevalence:.6f} AUC: {auc:.6f}"
    )


if __name__ == "__main__":
    main()
