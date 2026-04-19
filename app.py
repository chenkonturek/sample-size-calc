from flask import Flask, render_template, request
from calculator import calculate_sample_size, validate_inputs

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    defaults = {
        "baseline_pct": "5",
        "mde_pp": "1",
        "confidence_pct": "95",
        "power_pct": "80",
    }
    errors = []
    result = None
    form = defaults.copy()

    if request.method == "POST":
        form = {
            "baseline_pct": request.form.get("baseline_pct", ""),
            "mde_pp": request.form.get("mde_pp", ""),
            "confidence_pct": request.form.get("confidence_pct", ""),
            "power_pct": request.form.get("power_pct", ""),
        }
        errors, values = validate_inputs(
            form["baseline_pct"], form["mde_pp"], form["confidence_pct"], form["power_pct"]
        )
        if not errors:
            result = calculate_sample_size(**values)

    return render_template("index.html", form=form, errors=errors, result=result)


if __name__ == "__main__":
    app.run(debug=True)
