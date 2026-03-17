from flask import Flask
import sqlite3

app = Flask(__name__)

DB_NAME = "cybersentinel.db"


def get_attacks():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attacks ORDER BY timestamp DESC")

    rows = cursor.fetchall()
    conn.close()

    return rows


@app.route("/")
def dashboard():

    attacks = get_attacks()

    total = len(attacks)
    critical = len([a for a in attacks if a[6] == "CRITICAL"])
    high = len([a for a in attacks if a[6] == "HIGH"])

    html = f"""
    <html>
    <head>
        <title>CyberSentinel Dashboard</title>
        <style>
            body {{
                font-family: Arial;
                background-color: #0f172a;
                color: white;
                padding: 20px;
            }}

            h1 {{
                color: #38bdf8;
            }}

            .card {{
                background: #1e293b;
                padding: 15px;
                margin: 10px 0;
                border-radius: 10px;
            }}

            .critical {{ color: red; }}
            .high {{ color: orange; }}
            .medium {{ color: yellow; }}
            .low {{ color: lightgreen; }}

        </style>
    </head>

    <body>

        <h1>🛡 CyberSentinel Dashboard</h1>

        <div class="card">
            <h3>Total Attacks: {total}</h3>
            <h3>Critical: {critical}</h3>
            <h3>High: {high}</h3>
        </div>

        <h2>Recent Attacks</h2>
    """

    for attack in attacks:

        risk_class = attack[6].lower()

        html += f"""
        <div class="card">
            <p><strong>IP:</strong> {attack[1]}</p>
            <p><strong>Type:</strong> {attack[2]}</p>
            <p><strong>Attempts:</strong> {attack[3]}</p>
            <p><strong>Risk:</strong> <span class="{risk_class}">{attack[6]}</span></p>
            <p><strong>Time:</strong> {attack[7]}</p>
        </div>
        """

    html += "</body></html>"

    return html


if __name__ == "__main__":
    app.run(debug=True)