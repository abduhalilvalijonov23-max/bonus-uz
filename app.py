from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

def db():
    return sqlite3.connect("bonus.db")

with db() as con:
    con.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT UNIQUE,
        points INTEGER DEFAULT 0
    )
    """)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BONUS UZ</title>
<style>
body {
 background:#211747;color:white;
 font-family:Arial;text-align:center;padding:20px;
}
.card {
 background:#38265d;padding:20px;
 border-radius:18px;margin:15px 0;
}
input,button {
 padding:14px;border:0;border-radius:10px;
 margin:7px;font-size:16px;
}
button {background:#f6d76b;font-weight:bold;}
</style>
</head>
<body>
<h1>🎁 BONUS UZ</h1>
<div class="card">
<h2>Ro‘yxatdan o‘tish</h2>
<form action="/register" method="post">
<input name="phone" placeholder="+998901234567" required>
<br>
<button>Ro‘yxatdan o‘tish</button>
</form>
</div>
<p>📱 Telefon orqali kirish</p>
<p>🔵 Google orqali kirish — tez orada</p>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/register", methods=["POST"])
def register():
    phone = request.form.get("phone", "").strip()

    if not phone.startswith("+998") or len(phone) != 13:
        return "Telefon raqamini +998901234567 shaklida kiriting"

    try:
        with db() as con:
            con.execute(
                "INSERT INTO users (phone) VALUES (?)", (phone,)
            )
        return "BONUS UZ ga xush kelibsiz! Ro‘yxatdan o‘tdingiz."
    except sqlite3.IntegrityError:
        return "Bu telefon raqami oldin ro‘yxatdan o‘tgan."

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
