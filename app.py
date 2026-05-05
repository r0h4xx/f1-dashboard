from flask import Flask, render_template
import sqlite3

import os
app = Flask(__name__)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "f1.db")

print("Looking for DB at:", DB_PATH)

def get_standings():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM drivers ORDER BY team_name")
    rows = cursor.fetchall()
    conn.close()
    return rows

@app.route("/")
def index():
    standings = get_standings()
    return render_template("index.html", standings=standings)


@app.route("/races")
def races():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM races ORDER BY date")
    rows = cursor.fetchall()
    conn.close()
    return render_template("races.html", races=rows)

@app.route("/points")
def points():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT full_name, points FROM points ORDER BY points DESC")
    rows = cursor.fetchall()
    conn.close()
    names = [row[0] for row in rows]
    pts = [row[1] for row in rows]
    return render_template("points.html", names=names, pts=pts)


if __name__ == "__main__":
    app.run(debug=True)


