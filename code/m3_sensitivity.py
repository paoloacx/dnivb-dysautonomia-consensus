#!/usr/bin/env python3
"""Illustrative one-at-a-time numerical sensitivity analysis for autonomous M3.

This is not a global sensitivity proof, parameter estimation, or clinical
validation. Root counts refer only to sign changes found on the specified grid.
For the autonomous analysis c10=c40=0, which leaves the vector field unchanged
when T=0 and makes the corresponding capacity constraints explicit.
"""

import importlib.util
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "dnivb_reproduction", Path(__file__).with_name("gate1_calibration_mc.py")
)
REPRODUCTION = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPRODUCTION)

BASE_PARAMS = {
    "tau": (2.0, 14.0, 28.0, 180.0),
    "w13": 0.50,
    "w14": 0.40,
    "b2": 0.65,
    "w23": 0.30,
    "b3": 0.55,
    "w32": 0.40,
    "b4": 0.85,
    "K2": 0.22,
    "K3": 0.22,
    "K4": 0.22,
    "c10": 0.0,
    "c40": 0.0,
}


def capacity_violations(params):
    violations = []
    for key in ("w13", "w14", "b2", "w23", "b3", "w32", "b4"):
        if params[key] < 0.0:
            violations.append(f"{key}<0")
    for key in ("K2", "K3", "K4"):
        if params[key] <= 0.0:
            violations.append(f"{key}<=0")
    if any(value <= 0.0 for value in params["tau"]):
        violations.append("tau<=0")
    if params["c10"] + params["w13"] + params["w14"] > 1.0 + 1e-12:
        violations.append("c10+w13+w14>1")
    if params["b2"] + params["w23"] > 1.0 + 1e-12:
        violations.append("b2+w23>1")
    if params["b3"] + params["w32"] > 1.0 + 1e-12:
        violations.append("b3+w32>1")
    if params["c40"] + params["b4"] > 1.0 + 1e-12:
        violations.append("c40+b4>1")
    if 1.0 - params["w23"] * params["w32"] <= 1e-12:
        violations.append("singular_x2_x3_system")
    return violations


def m3_residual(x1, params):
    k2, k3, k4 = params["K2"], params["K3"], params["K4"]
    h2 = params["b2"] * x1 * x1 / (k2 * k2 + x1 * x1)
    h3 = params["b3"] * x1 * x1 / (k3 * k3 + x1 * x1)
    determinant = 1.0 - params["w23"] * params["w32"]
    x2 = (h2 + params["w23"] * h3) / determinant
    x3 = (params["w32"] * h2 + h3) / determinant
    x4 = params["b4"] * x2 * x2 / (k4 * k4 + x2 * x2)
    residual = params["w13"] * x3 + params["w14"] * x4 - x1
    return residual, (x1, x2, x3, x4)


def find_equilibria(params, grid_steps=10000):
    """Locate sign-change roots on a grid; no global uniqueness is implied."""
    equilibria = [(0.0, 0.0, 0.0, 0.0)]
    previous_x = 0.0
    previous_f, _ = m3_residual(0.0, params)
    for i in range(1, grid_steps + 1):
        x = i / grid_steps
        value, state_at_x = m3_residual(x, params)
        if value == 0.0:
            equilibria.append(state_at_x)
        elif previous_x > 0.0 and previous_f != 0.0 and previous_f * value < 0.0:
            lower, upper = previous_x, x
            f_low = previous_f
            for _ in range(60):
                midpoint = 0.5 * (lower + upper)
                middle_f, _ = m3_residual(midpoint, params)
                if middle_f == 0.0:
                    lower = upper = midpoint
                    break
                if f_low * middle_f < 0.0:
                    upper = midpoint
                else:
                    lower = midpoint
                    f_low = middle_f
            _, state = m3_residual(0.5 * (lower + upper), params)
            equilibria.append(state)
        previous_x, previous_f = x, value
    return equilibria


def m3_jacobian(state, params):
    x1, x2, _, _ = state

    def derivative(value, constant):
        return (2.0 * constant * constant * value) / (
            (constant * constant + value * value) ** 2
        )

    t1, t2, t3, t4 = params["tau"]
    return [
        [-1.0 / t1, 0.0, params["w13"] / t1, params["w14"] / t1],
        [params["b2"] / t2 * derivative(x1, params["K2"]), -1.0 / t2, params["w23"] / t2, 0.0],
        [params["b3"] / t3 * derivative(x1, params["K3"]), params["w32"] / t3, -1.0 / t3, 0.0],
        [0.0, params["b4"] / t4 * derivative(x2, params["K4"]), 0.0, -1.0 / t4],
    ]


def analyze_case(label, params, grid_steps=10000):
    violations = capacity_violations(params)
    if violations:
        print(f"{label} status=CapacityViolation violations={';'.join(violations)}")
        return {"status": "CapacityViolation"}

    try:
        equilibria = find_equilibria(params, grid_steps=grid_steps)
        chronic = max(equilibria, key=lambda state: state[0])
        matrix = m3_jacobian(chronic, params)
        eigenvalues = REPRODUCTION.poly_roots_durand_kerner(
            REPRODUCTION.charpoly_4x4(matrix)
        )
    except (ValueError, RuntimeError, ZeroDivisionError) as error:
        print(f"{label} status=NumericalFailure error={type(error).__name__}")
        return {"status": "NumericalFailure"}

    max_real = max(value.real for value in eigenvalues)
    positive = sum(1 for value in eigenvalues if value.real > 1e-12)
    print(
        f"{label} status=OK n_equilibria={len(equilibria)} "
        f"chronic_x1={chronic[0]:.4f} chronic_max_real={max_real:+.5f} "
        f"chronic_positive={positive}"
    )
    return {
        "status": "OK",
        "count": len(equilibria),
        "chronic_x1": chronic[0],
        "max_real": max_real,
    }


def perturbed_params(parameter, factor):
    params = dict(BASE_PARAMS)
    if parameter.startswith("tau"):
        index = int(parameter[-1]) - 1
        tau = list(params["tau"])
        tau[index] *= factor
        params["tau"] = tuple(tau)
    else:
        params[parameter] *= factor
    return params


def main():
    grid_steps = 10000
    parameters = (
        "w13", "w14", "b2", "w23", "b3", "w32", "b4",
        "K2", "K3", "K4", "tau1", "tau2", "tau3", "tau4",
    )
    factors = (0.8, 1.2)
    print(
        f"M3_OAT_Sensitivity scope=illustrative_autonomous c10=0 c40=0 "
        f"grid={grid_steps} factors=0.8,1.2"
    )
    print("note=counts_are_grid_sign_changes_not_global_uniqueness")
    base = analyze_case("base", BASE_PARAMS, grid_steps=grid_steps)
    if base["status"] != "OK":
        raise RuntimeError("Base M3 sensitivity case failed")
    results = []
    for parameter in parameters:
        for factor in factors:
            label = f"{parameter}_x{factor}"
            result = analyze_case(
                label, perturbed_params(parameter, factor), grid_steps=grid_steps
            )
            results.append(result)

    ok = sum(result["status"] == "OK" for result in results)
    capacity = sum(result["status"] == "CapacityViolation" for result in results)
    failures = sum(result["status"] == "NumericalFailure" for result in results)
    changed = sum(
        result["status"] == "OK"
        and (
            result["count"] != base["count"]
            or abs(result["chronic_x1"] - base["chronic_x1"]) > 5e-4
        )
        for result in results
    )
    unstable = sum(
        result["status"] == "OK" and result["max_real"] >= -1e-12
        for result in results
    )
    print(
        f"summary perturbed_cases={len(results)} ok={ok} "
        f"capacity_violations={capacity} numerical_failures={failures} "
        f"changed_equilibrium_cases={changed} chronic_unstable_cases={unstable}"
    )


if __name__ == "__main__":
    main()
