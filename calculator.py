import math
from scipy.stats import norm


def calculate_sample_size(baseline: float, mde: float, alpha: float, power: float) -> dict:
    p1, p2 = baseline, baseline + mde
    z_alpha = norm.ppf(1 - alpha / 2)
    z_beta = norm.ppf(power)
    # Fleiss two-proportion two-tailed z-test
    n = (z_alpha + z_beta) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2
    per_variation = math.ceil(n)
    return {
        "per_variation": per_variation,
        "total": per_variation * 2,
        "baseline": baseline,
        "target_rate": p2,
        "alpha": alpha,
        "power": power,
    }


def validate_inputs(baseline_pct: str, mde_pp: str, confidence_pct: str, power_pct: str):
    errors = []
    values = {}

    try:
        baseline = float(baseline_pct) / 100
        if not (0 < baseline < 1):
            errors.append("Baseline rate must be between 0% and 100% (exclusive).")
        else:
            values["baseline"] = baseline
    except (TypeError, ValueError):
        errors.append("Baseline rate must be a number.")

    try:
        mde = float(mde_pp) / 100
        if mde <= 0:
            errors.append("Minimum detectable effect must be greater than 0.")
        else:
            values["mde"] = mde
    except (TypeError, ValueError):
        errors.append("Minimum detectable effect must be a number.")

    try:
        alpha = 1 - float(confidence_pct) / 100
        if not (0 < alpha < 1):
            errors.append("Confidence level must be between 0% and 100% (exclusive).")
        else:
            values["alpha"] = alpha
    except (TypeError, ValueError):
        errors.append("Confidence level must be a number.")

    try:
        power = float(power_pct) / 100
        if not (0 < power < 1):
            errors.append("Power must be between 0% and 100% (exclusive).")
        else:
            values["power"] = power
    except (TypeError, ValueError):
        errors.append("Power must be a number.")

    if not errors and values.get("baseline", 0) + values.get("mde", 0) >= 1:
        errors.append("Baseline rate + MDE must be less than 100%.")

    return errors, values
