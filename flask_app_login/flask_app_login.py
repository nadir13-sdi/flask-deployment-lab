from datetime import datetime
import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)
db_name = "test.db"


@app.route("/")
def index():
    now = datetime.now().strftime("%H:%M:%S")
    return f"""
    <html>
    <head><title>App 2</title></head>
    <body style="background-color: #ffffff; font-family: 'Times New Roman', serif; padding: 10px;">
        <h1>App 2 - Login Service</h1>
        <h2>Heure : {now}</h2>
    </body>
    </html>
    """


@app.route("/signup/v2", methods=["GET", "POST"])
def signup_v2():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute(
        """CREATE TABLE IF NOT EXISTS USER_HASH
           (USERNAME TEXT PRIMARY KEY NOT NULL,
            HASH TEXT NOT NULL);"""
    )
    conn.commit()
    try:
        hash_value = hashlib.sha256(request.form["password"].encode()).hexdigest()
        c.execute(
            "INSERT INTO USER_HASH (USERNAME, HASH) VALUES (?, ?)",
            (request.form["username"], hash_value),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return "username has been registered."
    return "signup success"


def verify_hash(username, password):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    query = "SELECT HASH FROM USER_HASH WHERE USERNAME = ?"
    c.execute(query, (username,))
    records = c.fetchone()
    conn.close()
    if not records:
        return False
    return records[0] == hashlib.sha256(password.encode()).hexdigest()


@app.route("/login/v2", methods=["GET", "POST"])
def login_v2():
    error = None
    if request.method == "POST":
        if verify_hash(request.form["username"], request.form["password"]):
            error = "login success"
        else:
            error = "Invalid username/password"
    else:
        error = "Invalid Method"
    return error


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5555, ssl_context="adhoc")
