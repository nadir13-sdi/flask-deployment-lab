from datetime import datetime
import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)
db_name = "test.db"


def init_db():
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute(
        """CREATE TABLE IF NOT EXISTS USER_HASH
           (USERNAME TEXT PRIMARY KEY NOT NULL,
            HASH TEXT NOT NULL);"""
    )
    conn.commit()
    conn.close()


@app.route("/")
def index():
    now = datetime.now().strftime("%H:%M:%S")
    return f"""
    <html>
    <head><title>App 2</title></head>
    <body style="background-color: #ffffff; font-family: 'Times New Roman', serif; padding: 10px;">
        <h1>App 2 - Login Service</h1>
        <h2>Heure : <span id="clock">{now}</span></h2>

        <h3>Connexion</h3>
        <form action="/login/v2" method="POST">
            Username : <input type="text" name="username" required><br><br>
            Password : <input type="password" name="password" required><br><br>
            <button type="submit">Se connecter</button>
        </form>

        <hr>
        <h3>Créer un compte</h3>
        <form action="/signup/v2" method="POST">
            Username : <input type="text" name="username" required><br><br>
            Password : <input type="password" name="password" required><br><br>
            <button type="submit">S'inscrire</button>
        </form>

        <script>
            function updateClock() {{
                const d = new Date();
                const pad = n => String(n).padStart(2, '0');
                document.getElementById('clock').textContent =
                    pad(d.getHours()) + ':' + pad(d.getMinutes()) + ':' + pad(d.getSeconds());
            }}
            setInterval(updateClock, 1000);
        </script>
    </body>
    </html>
    """


@app.route("/signup/v2", methods=["GET", "POST"])
def signup_v2():
    init_db()
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    try:
        hash_value = hashlib.sha256(request.form["password"].encode()).hexdigest()
        c.execute(
            "INSERT INTO USER_HASH (USERNAME, HASH) VALUES (?, ?)",
            (request.form["username"], hash_value),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return "username has been registered."
    conn.close()
    return "signup success"


def verify_hash(username, password):
    init_db()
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
    if request.method == "POST":
        if verify_hash(request.form["username"], request.form["password"]):
            return "login success"
        return "Invalid username/password"
    return "Invalid Method"


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5555, ssl_context="adhoc")
