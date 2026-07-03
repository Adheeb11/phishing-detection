from flask import Flask, jsonify, render_template, request

from detect_email import analyze_email, load_model

app = Flask(__name__)

try:
    model = load_model()
except FileNotFoundError as error:
    model = None
    model_error = str(error)


@app.route("/")
def index():
    return render_template("index.html", model_ready=model is not None)


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    if model is None:
        return jsonify({"error": model_error}), 503

    data = request.get_json(silent=True) or {}
    email = data.get("email", "").strip()

    if not email:
        return jsonify({"error": "Email content is required."}), 400

    return jsonify(analyze_email(email, model))


if __name__ == "__main__":
    app.run(debug=True)
