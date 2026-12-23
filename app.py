import sqlite3
from flask import Flask, request

app = Flask(__name__)

# Deliberate fake secret for GHAS Secret Scanning (do NOT use real credentials)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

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
