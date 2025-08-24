from flask import Flask
import requests, os

app = Flask(__name__)
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:3000")

@app.route("/")
def home():
    try:
        response = requests.get(f"{BACKEND_URL}/api/health")
        return f"Hello from Flask! Backend says: {response.json()}"
    except Exception as e:
        return f"Could not reach backend. Error: {str(e)}"

@app.route("/healthz")
def healthz():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
