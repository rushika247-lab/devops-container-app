import os
from flask import Flask, jsonify

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "DevOps Container App")
APP_ENV = os.getenv("APP_ENV", "Development")


@app.route("/")
def home():
    return f"""
    <h1>{APP_NAME}</h1>
    <h2>Application is running!</h2>
    <p>Environment: {APP_ENV}</p>
    <p>Welcome to my DevOps Internship Project!</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "environment": APP_ENV
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))