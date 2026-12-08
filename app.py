import sqlite3
from flask import Flask, render_template

app=Flask(__name__)

def get_db():
    conn=sqlite3.connect("database.db")
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    conn=get_db()
    with open("schema.sql") as f:
        conn.executescript(f.read())
    conn.close()

@app.route("/")
def index():
    conn=get_db()
    tareas=conn.execute("SELECT * FROM tareas ORDER BY creada_en DESC").fetchall()
    conn.close()
    return render_template("index.html",tareas=tareas)

if __name__=="__main__":
    init_db()
    app.run(debug=True)