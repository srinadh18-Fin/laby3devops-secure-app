import sqlite3
from flask import Flask, request

app = Flask(__name__)

# Deliberate fake secret for GHAS Secret Scanning (do NOT use real credentials)
AWS_ACCESS_KEY_ID = "AKIAQ3Z7X9M2P4K8L6N2"
AWS_SECRET_ACCESS_KEY = "1azHsoAxGe997n0Yx4l/DwqwcaJMe94fjFDmSBvT"

@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Deliberate SQL injection pattern for CodeQL
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return str(cursor.fetchall())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
SLACK_WEBHOOK = "https://hooks.slack.com/services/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"
