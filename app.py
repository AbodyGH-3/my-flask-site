from flask import Flask, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder="static")
CORS(app)

# Serve the homepage
@app.route("/")
def index():
    return send_from_directory("static", "index.html")

# Example API
@app.route("/api/test")
def test():
    return {"message": "API is working!"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
