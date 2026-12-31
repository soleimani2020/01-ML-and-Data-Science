import pandas as pd
from flask import Flask, render_template, request

from src.chart import make_chart
from src.history import load_history, save_result
from src.predict import predict

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():
    uploaded = request.files["battery_data"]

    try:
        curve = pd.read_csv(uploaded)
        result = predict(curve)
    except ValueError:
        message = "Please upload a complete charging curve as a CSV file."
        return render_template("index.html", error=message)

    save_result(uploaded.filename, result)
    chart = make_chart(curve)
    return render_template("result.html", result=result, chart=chart)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    uploaded = request.files["battery_data"]

    try:
        curve = pd.read_csv(uploaded)
        return predict(curve)
    except ValueError as problem:
        return {"error": str(problem)}, 400


@app.route("/history")
def history():
    return render_template("history.html", rows=load_history())
