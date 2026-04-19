# A/B Test Sample Size Calculator

A browser-based tool that answers: given a baseline conversion rate, minimum detectable effect (MDE), confidence level, and statistical power target — how many users per variation (and total) are required?

## Usage

```bash
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000`, fill in the four inputs, and submit.

## Inputs

| Field | Description | Default |
|---|---|---|
| Baseline rate | Current conversion rate (%) | 5% |
| MDE | Minimum detectable effect (percentage points) | 1 pp |
| Confidence level | 1 − α (%) | 95% |
| Power | 1 − β (%) | 80% |

## Example

Baseline 5%, MDE +1 pp, 95% confidence, 80% power → **~8,155 per variation / ~16,310 total**

> Note: third-party tools like Optimizely may report lower numbers (~3,196) due to proprietary formula variants.

## Formula

Fleiss two-proportion two-tailed z-test via `scipy`:

```
n = (z_{α/2} + z_β)² × [p1(1−p1) + p2(1−p2)] / (p2−p1)²
```

## Project Structure

```
sample-size-calc/
├── app.py              # Flask routes (GET + POST /)
├── calculator.py       # Pure statistical logic, no Flask dependency
├── requirements.txt    # flask, scipy
└── templates/
    └── index.html      # Server-rendered form + results
```

## Stack

- **Backend**: Flask (Python)
- **Statistics**: SciPy (`norm.ppf`)
- **Frontend**: Plain HTML + CSS, server-side rendering, no JS framework
