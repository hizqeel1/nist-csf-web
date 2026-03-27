import json
import os
from flask import Flask, render_template, request, redirect, url_for, flash

from nist_engine import NISTCSFAutomationEngine, CSF_CORE

app = Flask(__name__)
app.secret_key = "replace-this-with-a-better-secret-key"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

engine = NISTCSFAutomationEngine(CSF_CORE)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sample")
def sample():
    sample_data = engine.create_sample_assessment()
    normalized = engine.normalize_assessment(sample_data)
    report = engine.generate_report(normalized)
    return render_template("result.html", report=report, source_name="Built-in Sample Assessment")


@app.route("/run", methods=["POST"])
def run_assessment():
    uploaded_file = request.files.get("assessment_file")

    if not uploaded_file or uploaded_file.filename == "":
        flash("Please upload a JSON file first.")
        return redirect(url_for("index"))

    if not uploaded_file.filename.lower().endswith(".json"):
        flash("Only .json files are allowed.")
        return redirect(url_for("index"))

    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
    uploaded_file.save(file_path)

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)

        normalized = engine.normalize_assessment(raw_data)
        report = engine.generate_report(normalized)

        return render_template("result.html", report=report, source_name=uploaded_file.filename)

    except json.JSONDecodeError:
        flash("The uploaded file is not valid JSON.")
        return redirect(url_for("index"))
    except Exception as e:
        flash(f"Error while processing file: {str(e)}")
        return redirect(url_for("index"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)