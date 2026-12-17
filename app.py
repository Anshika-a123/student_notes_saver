from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("notes.db")

@app.route("/", methods=["GET", "POST"])
def home():
    db = connect_db()
    cur = db.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        subject TEXT,
        content TEXT,
        date TEXT
    )
    """)

    if request.method == "POST":
        title = request.form["title"]
        subject = request.form["subject"]
        content = request.form["content"]

        cur.execute(
            "INSERT INTO notes VALUES (NULL,?,?,?,?)",
            (title, subject, content,
             datetime.now().strftime("%d-%m-%Y %H:%M"))
        )
        db.commit()

    cur.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = cur.fetchall()
    db.close()

    return render_template("index.html", notes=notes)

@app.route("/delete/<int:id>")
def delete(id):
    db = connect_db()
    db.execute("DELETE FROM notes WHERE id=?", (id,))
    db.commit()
    db.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)