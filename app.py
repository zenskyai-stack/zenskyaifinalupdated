import os
import sqlite3
from flask import Flask, render_template
from flask_cors import CORS
from flask_mail import Mail

from config import Config
from routes.contact_routes import contact_bp

mail = Mail()

def init_db():
    os.makedirs("database", exist_ok=True)
    conn = sqlite3.connect("database/zensky.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        company TEXT,
        email TEXT,
        phone TEXT,
        service TEXT,
        message TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

init_db()

app = Flask(__name__, template_folder="template")
app.config.from_object(Config)

CORS(app)

mail.init_app(app)

app.register_blueprint(contact_bp)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
