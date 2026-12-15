from datetime import datetime
import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)
db_name = "test.db"

def init_db():
    conn = sqlite3.connect(db_name)
    conn.execute("CREATE TABLE IF NOT EXISTS USER_HASH (USERNAME TEXT PRIMARY KEY NOT NULL, HASH TEXT NOT NULL);")
    conn.commit()
    conn.close()

@app.route("/")
def index():
    now = datetime.now().strftime("%H:%M:%S")
    return f"""
    <html>
    <head><title>App 2 - Login & Admin</title></head>
    <body style="font-family: Arial, sans-serif; padding: 20px;">
        <h1>App 2 - Login Service</h1>
        <h2>Heure : <span id="clock">{now}</span></h2>
        <h3>Connexion</h3>
        <form action="/login/v2" method="POST">
            Username : <input type="text" name="username" required><br><br>
            Password : <input type="password" name="password" required><br><br>
            <button type="submit">Se connecter</button>
        </form>
        <hr><h3>Inscription</h3>
        <form action="/signup/v2" method="POST">
            Username : <input type="text" name="username" required><br><br>
            Password : <input type="password" name="password" required><br><br>
            <button type="submit">S'inscrire</button>
        </form>
        <hr><h3>Administration (Base de donnees)</h3>
        <form action="/admin" method="POST">
            Admin User : <input type="text" name="username" value="admin" required><br><br>
            Admin Pass : <input type="password" name="password" required><br><br>
            <button type="submit">Afficher les utilisateurs</button>
        </form>
        <script>
            setInterval(() => {{
                const d = new Date(), p = n => String(n).padStart(2, '0');
                document.getElementById('clock').textContent = p(d.getHours())+':'+p(d.getMinutes())+':'+p(d.getSeconds());
            }}, 1000);
        </script>
    </body>
    </html>
    """

@app.route("/signup/v2", methods=["POST"])
def signup_v2():
    init_db()
    conn = sqlite3.connect(db_name)
    try:
        h = hashlib.sha256(request.form["password"].encode()).hexdigest()
        conn.execute("INSERT INTO USER_HASH (USERNAME, HASH) VALUES (?, ?)", (request.form["username"], h))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return "username has been registered. <br><a href='/'>Retour</a>"
    conn.close()
    return "signup success <br><a href='/'>Retour</a>"

@app.route("/login/v2", methods=["POST"])
def login_v2():
    init_db()
    conn = sqlite3.connect(db_name)
    rec = conn.execute("SELECT HASH FROM USER_HASH WHERE USERNAME = ?", (request.form["username"],)).fetchone()
    conn.close()
    if rec and rec[0] == hashlib.sha256(request.form["password"].encode()).hexdigest():
        return "login success <br><a href='/'>Retour</a>"
    return "Invalid username/password <br><a href='/'>Retour</a>"

@app.route("/admin", methods=["POST"])
def admin():
    if request.form.get("username") != "admin" or request.form.get("password") != "admin123":
        return "Acces refuse <br><a href='/'>Retour</a>"
    init_db()
    conn = sqlite3.connect(db_name)
    rows = conn.execute("SELECT USERNAME, HASH FROM USER_HASH").fetchall()
    conn.close()
    tr = "".join(f"<tr><td>{u}</td><td style='font-family:monospace;'>{h}</td></tr>" for u, h in rows) or "<tr><td colspan='2'>Vide</td></tr>"
    return f"<h2>Utilisateurs test.db ({len(rows)})</h2><table border='1' cellpadding='6'><tr><th>Username</th><th>SHA-256</th></tr>{tr}</table><br><a href='/'>Retour</a>"

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5555, ssl_context="adhoc")
