
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>PETER XEE UNIVERSE</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #050816;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 40px 15px;
            }
            h1 {
                color: #00aaff;
                font-size: 32px;
            }
            .card {
                background: #101a35;
                padding: 25px;
                margin: 20px auto;
                border-radius: 15px;
                max-width: 400px;
            }
            a {
                color: #00d9ff;
            }
        </style>
    </head>
    <body>
        <h1>PETER XEE UNIVERSE</h1>
        <p>IMPOSSIBLE VISUALS</p>
        <div class="card">
            <h2>Welcome to my universe</h2>
            <p>Games, apps and futuristic experiments.</p>
        </div>
        <p>Created by PETER XEE</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
