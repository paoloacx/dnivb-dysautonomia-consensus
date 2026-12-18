#!/usr/bin/env python3
"""Independent statistical checks for values quoted in the DNIVB draft.

Standard Python library only. These are calculations under stated assumptions,
not validation of the proposed clinical trials or of their data.
"""

import math
from statistics import NormalDist


NORMAL = NormalDist()
SQRT2 = math.sqrt(2.0)


def norm_cdf(value):
    return 0.5 * (1.0 + math.erf(value / SQRT2))


def simpson_function(function, lower, upper, intervals):
    if intervals <= 0 or intervals % 2:
        raise ValueError("Simpson integration requires a positive even interval count")
    dx = (upper - lower) / intervals
    total = function(lower) + function(upper)
    total += 4.0 * sum(function(lower + i * dx) for i in range(1, intervals, 2))
    total += 2.0 * sum(function(lower + i * dx) for i in range(2, intervals, 2))
    return total * dx / 3.0


def normal_power(alpha, standard_error, effect):
    critical = NORMAL.inv_cdf(1.0 - alpha / 2.0)
    noncentrality = abs(effect) / standard_error
    return norm_cdf(-critical - noncentrality) + 1.0 - norm_cdf(critical - noncentrality)


def two_proportion_power(n1, n2, p1, p2, alpha=0.05):
    critical = NORMAL.inv_cdf(1.0 - alpha / 2.0)
    pooled = (n1 * p1 + n2 * p2) / (n1 + n2)
    se0 = math.sqrt(pooled * (1.0 - pooled) * (1.0 / n1 + 1.0 / n2))
    se1 = math.sqrt(p1 * (1.0 - p1) / n1 + p2 * (1.0 - p2) / n2)
    difference = abs(p1 - p2)
    return norm_cdf((-critical * se0 - difference) / se1) + 1.0 - norm_cdf(
        (critical * se0 - difference) / se1
    )


def wilson_interval(successes, total, confidence=0.95):
    z = NORMAL.inv_cdf(1.0 - (1.0 - confidence) / 2.0)
    proportion = successes / total
    denominator = 1.0 + z * z / total
    center = (proportion + z * z / (2.0 * total)) / denominator
    half = z * math.sqrt(
        proportion * (1.0 - proportion) / total + z * z / (4.0 * total * total)
    ) / denominator
    return center - half, center + half


def student_t_pdf(value, degrees_freedom):
    return math.exp(
        math.lgamma((degrees_freedom + 1.0) / 2.0)
        - math.lgamma(degrees_freedom / 2.0)
        - 0.5 * math.log(degrees_freedom * math.pi)
        - ((degrees_freedom + 1.0) / 2.0)
        * math.log1p(value * value / degrees_freedom)
    )


def student_t_cdf_positive(value, degrees_freedom):
    integral = simpson_function(
        lambda x: student_t_pdf(x, degrees_freedom),
        0.0,
        value,
        intervals=2000,
    )
    return 0.5 + integral


def student_t_critical(degrees_freedom, alpha=0.05):
    target = 1.0 - alpha / 2.0
    lower, upper = 0.0, 10.0
    for _ in range(40):
        midpoint = 0.5 * (lower + upper)
        if student_t_cdf_positive(midpoint, degrees_freedom) < target:
            lower = midpoint
        else:
            upper = midpoint
    return 0.5 * (lower + upper)


def noncentral_t_power(degrees_freedom, critical, noncentrality):
    # Integrate over V ~ chi-square(df). The upper limit is more than 12
    # standard deviations above the mean plus a conservative margin.
    upper = degrees_freedom + 12.0 * math.sqrt(2.0 * degrees_freedom) + 40.0

    def integrand(value):
        if value <= 0.0:
            return 0.0
        log_density = (
            (degrees_freedom / 2.0 - 1.0) * math.log(value)
            - value / 2.0
            - (degrees_freedom / 2.0) * math.log(2.0)
            - math.lgamma(degrees_freedom / 2.0)
        )
        threshold = critical * math.sqrt(value / degrees_freedom)
        conditional = norm_cdf(-threshold - noncentrality) + 1.0 - norm_cdf(
            threshold - noncentrality
        )
        return math.exp(log_density) * conditional

    return simpson_function(integrand, 0.0, upper, intervals=4000)


def main():
    wilson48 = wilson_interval(48, 50)
    wilson47 = wilson_interval(47, 50)
    print(
        f"Wilson_48_50: [{wilson48[0]:.6f}, {wilson48[1]:.6f}] "
        f"Wilson_47_50_lower: {wilson47[0]:.6f}"
    )
    print(
        f"NormalPower_H1_H2_delta6: {normal_power(0.0125, 1.458, 6.0):.6f} "
        f"NormalPower_H1_H2_delta6_5: {normal_power(0.0125, 1.458, 6.5):.6f}"
    )
    print(
        f"NormalPower_H3_delta9: {normal_power(0.025, 2.916, 9.0):.6f} "
        f"NormalPower_H3_delta10: {normal_power(0.025, 2.916, 10.0):.6f}"
    )
    print(f"NormalPower_H4_delta9: {normal_power(0.0125, 2.0621, 9.0):.6f}")
    print(
        f"NormalPower_withdrawal_40: {two_proportion_power(40, 40, 0.80, 0.45):.6f} "
        f"NormalPower_withdrawal_20: {two_proportion_power(20, 20, 0.80, 0.45):.6f}"
    )

    standard_error = 11.5 * math.sqrt(2.0 / 35.0)
    for degrees_freedom in (63, 68):
        critical = student_t_critical(degrees_freedom)
        for effect in (8.0, 8.5):
            power = noncentral_t_power(
                degrees_freedom, critical, effect / standard_error
            )
            effect_label = str(effect).replace(".", "_")
            print(
                f"NoncentralT_df{degrees_freedom}_delta{effect_label}: {power:.6f} "
                f"critical: {critical:.8f}"
            )


if __name__ == "__main__":
    main()
