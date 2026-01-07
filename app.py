from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to DevOps Demo Application!"

@app.route("/health")
def health():
    return jsonify(status="UP")

@app.route("/api/info")
def info():
    return jsonify(
        app="DevOps Demo",
        version="1.0",
        status="Running"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
