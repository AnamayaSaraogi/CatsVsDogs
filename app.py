
from flask import Flask, render_template, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DB_PATH = DB_PATH = os.environ.get("DB_PATH", "/data/votes.db")


def initialize_database():
    os.makedirs("/data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS votes (
            animal TEXT PRIMARY KEY,
            count INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO votes (animal, count)
        VALUES ('cat', 0), ('dog', 0)
    """)

    conn.commit()
    conn.close()


def get_votes():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT animal, count FROM votes")
    votes = dict(cursor.fetchall())

    conn.close()
    return votes


@app.route("/")
def home():
    votes = get_votes()
    return render_template("index.html", votes=votes)


@app.route("/vote/<animal>", methods=["POST"])
def vote(animal):
    if animal not in ["cat", "dog"]:
        return "Invalid vote", 400

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE votes SET count = count + 1 WHERE animal = ?",
        (animal,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


initialize_database()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
