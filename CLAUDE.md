# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Browser-based A/B test sample size calculator. Given a baseline conversion rate, minimum detectable effect (MDE), confidence level, and power target, it returns the required sample size per variation and total. See `specs/specs.md` for the full product spec.

## Commands

```bash
pip install -r requirements.txt   # flask, scipy
python app.py                     # dev server at http://localhost:5000
```

## Architecture

Two-layer Flask app — statistical logic is fully decoupled from the web layer.

**`calculator.py`** — pure functions, no Flask dependency
- `calculate_sample_size(baseline, mde, alpha, power)` — Fleiss two-proportion two-tailed z-test via scipy. All arguments are decimals (e.g. 0.05, not 5). Returns a dict with `per_variation`, `total`, and echo of inputs.
- `validate_inputs(baseline_pct, mde_pp, confidence_pct, power_pct)` — converts user-facing percent/pp strings to decimals, validates ranges, returns `(errors, values)`.

**`app.py`** — single route `GET/POST /`. On POST, calls `validate_inputs` then `calculate_sample_size`; passes result into the template. Defaults: baseline=5%, MDE=1 pp, confidence=95%, power=80%.

**`templates/index.html`** — server-side rendered; form + results in one page. No JS framework. Inputs are in user-friendly units (%, pp); conversion to decimals happens in `validate_inputs`.

## Formula

Fleiss two-proportion two-tailed z-test:

```
n = (z_{α/2} + z_β)² × [p1(1−p1) + p2(1−p2)] / (p2−p1)²
```

Produces ~8,155 per variation for the reference case (5%→6%, α=0.05, power=80%). Third-party tools like Optimizely may report ~3,196 due to proprietary formula variants.
