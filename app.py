
import os
from flask import Flask, send_from_directory, jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# HOME PAGE
@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

# UNIVERSE DASHBOARD
@app.route("/universe")
@app.route("/universe.html")
def universe():
    return send_from_directory(BASE_DIR, "universe.html")

# CSS FILES
@app.route("/style.css")
def styles():
    return send_from_directory(BASE_DIR, "style.css")

# JAVASCRIPT FILES
@app.route("/script.js")
def scripts():
    return send_from_directory(BASE_DIR, "script.js")

# GAME CENTRE
@app.route("/games")
def games():
    return jsonify({
        "universe": "PETER XEE UNIVERSE",
        "games": [
            {
                "name": "XEE CITY",
                "type": "Open World Car Game",
                "status": "In Development"
            },
            {
                "name": "XEE RACING",
                "type": "Racing",
                "status": "Coming Soon"
            },
            {
                "name": "XEE SPACE",
                "type": "Adventure",
                "status": "Coming Soon"
            }
        ]
    })

# AI LABORATORY
@app.route("/api/lab")
def lab():
    return jsonify({
        "name": "PETER XEE AI LAB",
        "status": "ONLINE",
        "projects": [
            "XEE AI",
            "XEE CREATIVE"
        ]
    })

# SYSTEM STATUS
@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "system": "PETER XEE UNIVERSE",
        "version": "2.0"
    })

# ERROR HANDLING
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Page not found",
        "system": "PETER XEE UNIVERSE"
    }), 404

# START SERVER
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
