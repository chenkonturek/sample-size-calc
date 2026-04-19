# Plan: A/B Test Sample Size Calculator — Web App

## Context

Build a browser-based sample size calculator for A/B testing. The user needs to answer: "Given a baseline conversion rate, a minimum detectable effect, a confidence level, and a power target — how many users per variation (and total) are required?" The example case is 5% baseline, 1 pp lift, 95% confidence, 80% power → ~3,196 per variation / 6,392 total.

## Stack

- **Backend**: Flask (Python) — lightweight, zero boilerplate
- **Statistics**: `statsmodels` — `NormalIndPower` + `proportion_effectsize` (Cohen's h two-proportion z-test)
- **Frontend**: Plain HTML + CSS form; server-side rendering on POST (no JS framework needed)

## File Structure

```
sample-size-calc/
├── app.py              # Flask routes (GET + POST /)
├── calculator.py       # Pure statistical logic, no Flask dependency
├── requirements.txt    # flask, statsmodels, scipy
└── templates/
    └── index.html      # Form inputs + results section
```

## Implementation Details

### calculator.py

```python
import math
from statsmodels.stats.proportion import proportion_effectsize
from statsmodels.stats.power import NormalIndPower

def calculate_sample_size(baseline: float, mde: float, alpha: float, power: float) -> dict:
    p2 = baseline + mde
    effect_size = proportion_effectsize(p2, baseline)   # Cohen's h
    n = NormalIndPower().solve_power(effect_size, power=power, alpha=alpha, ratio=1)
    per_variation = math.ceil(n)
    return {
        "per_variation": per_variation,
        "total": per_variation * 2,
        "baseline": baseline,
        "target_rate": p2,
        "alpha": alpha,
        "power": power,
    }
```

### app.py

- `GET /` — renders `index.html` with defaults (baseline=5%, mde=1%, α=0.05, power=0.80)
- `POST /` — parses form fields, calls `calculate_sample_size`, re-renders template with `result` dict
- Input validation: convert to float, check 0 < baseline < 1, 0 < mde, baseline+mde < 1, 0 < alpha < 1, 0 < power < 1; surface errors in-page

### templates/index.html

- Form with four numeric inputs: baseline rate (%), MDE in pp, confidence level (%), power (%)
- On POST with valid inputs, show results block: per-variation count, total count, and input echo
- Inline error messages for invalid inputs

## Verification

1. `pip install -r requirements.txt`
2. `python app.py`
3. Open `http://localhost:5000`
4. Enter: baseline=5, lift=1, confidence=95, power=80 → results appear inline
5. Test edge cases: mde=0, baseline=99%, baseline+mde>100% → validation errors shown
