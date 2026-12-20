from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Hello from Azure App Service (Free F1 Tier)!</h1>
    <p>This Python Flask starter app is live on Azure for Students.</p>
    <p>Health check: <a href="/health">/health</a></p>
    """


@app.route("/health")
def health():
    return jsonify(status="ok", framework="flask")


if __name__ == "__main__":
    app.run(debug=False)
