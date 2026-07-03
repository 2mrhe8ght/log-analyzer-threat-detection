from flask import Flask, render_template, request, redirect, url_for
from parser import parse_log
from analyzer import analyze_logs
from report import export_csv
from flask import send_file
import os

app = Flask(__name__)
latest_analysis = {}

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload")
def upload():
    return render_template("upload.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/export")
def export():

    filepath, filename = export_csv(latest_analysis["logs"])

    return send_file(
        filepath,
        as_attachment=True,
        download_name=filename
    )


@app.route("/upload-log", methods=["POST"])
def upload_log():

    if "logfile" not in request.files:
        return redirect(url_for("upload"))

    file = request.files["logfile"]

    if file.filename == "":
        return redirect(url_for("upload"))

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    logs = parse_log(filepath)

    analysis = analyze_logs(logs)
    global latest_analysis
    latest_analysis = analysis

    return render_template(
        "dashboard.html",
        analysis=analysis
    )


if __name__ == "__main__":
    app.run(debug=True)