
import os

from flask import Flask, jsonify

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "DevOps Container App")
APP_ENV = os.getenv("APP_ENV", "Development")
PORT = int(os.getenv("PORT", "5000"))


@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{APP_NAME}</title>

        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}

            body {{
                font-family: Arial, sans-serif;
                min-height: 100vh;
                background: linear-gradient(135deg, #667eea, #764ba2, #ec4899);
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 25px;
                color: white;
            }}

            .container {{
                width: 100%;
                max-width: 850px;
                background: rgba(255,255,255,0.13);
                backdrop-filter: blur(18px);
                border: 1px solid rgba(255,255,255,0.25);
                border-radius: 25px;
                padding: 45px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.2);
            }}

            .tag {{
                display: inline-block;
                background: rgba(255,255,255,0.2);
                padding: 9px 17px;
                border-radius: 30px;
                font-size: 13px;
                margin-bottom: 25px;
            }}

            h1 {{
                font-size: clamp(30px, 6vw, 48px);
                margin-bottom: 15px;
            }}

            .subtitle {{
                color: #eee8ff;
                line-height: 1.7;
                margin-bottom: 30px;
            }}

            .status {{
                background: rgba(22, 163, 74, 0.2);
                border: 1px solid #86efac;
                padding: 15px;
                border-radius: 14px;
                margin-bottom: 30px;
                color: #dcfce7;
            }}

            .dot {{
                display: inline-block;
                width: 10px;
                height: 10px;
                background: #4ade80;
                border-radius: 50%;
                margin-right: 8px;
            }}

            .cards {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
                gap: 18px;
            }}

            .card {{
                background: rgba(255,255,255,0.14);
                border: 1px solid rgba(255,255,255,0.18);
                padding: 23px;
                border-radius: 17px;
            }}

            .card h3 {{
                font-size: 14px;
                color: #e9d5ff;
                margin-bottom: 12px;
            }}

            .card p {{
                font-size: 20px;
                font-weight: bold;
                overflow-wrap: anywhere;
            }}

            .button {{
                display: inline-block;
                margin-top: 30px;
                padding: 14px 23px;
                border-radius: 12px;
                background: white;
                color: #764ba2;
                text-decoration: none;
                font-weight: bold;
                transition: 0.3s;
            }}

            .button:hover {{
                transform: translateY(-3px);
                background: #f3e8ff;
            }}

            footer {{
                margin-top: 35px;
                color: #e9d5ff;
                font-size: 13px;
                text-align: center;
            }}
        </style>
    </head>

    <body>
        <div class="container">

            <div class="tag">🚀 DEVOPS ENGINEERING PROJECT</div>

            <h1>{APP_NAME}</h1>

            <p class="subtitle">
                Welcome to my containerised Flask application!
                Built with Python and powered by Docker.
            </p>

            <div class="status">
                <span class="dot"></span>
                <strong>LIVE — Application Running Successfully</strong>
            </div>

            <div class="cards">

                <div class="card">
                    <h3>🐳 CONTAINER STATUS</h3>
                    <p>Running</p>
                </div>

                <div class="card">
                    <h3>🌍 ENVIRONMENT</h3>
                    <p>{APP_ENV}</p>
                </div>

                <div class="card">
                    <h3>⚡ APPLICATION</h3>
                    <p>Flask + Python</p>
                </div>

            </div>

            <a class="button" href="/health">
                Check Application Health →
            </a>

            <footer>
                Developed as part of the 30-Day DevOps Engineering Internship
                <br><br>
                Built with ❤️ using Python, Flask & Docker
            </footer>

        </div>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "environment": APP_ENV
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
