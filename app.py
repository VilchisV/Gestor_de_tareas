import sqlite3
from flask import Flask, render_template, request,redirect,url_for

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

@app.route("/agregar",methods=["POST"])
def agregar():
    titulo=request.form["titulo"].strip()
    descripcion=request.form.get("descripcion","")
    fecha_limite=request.form.get("fecha_limite") or None

    if titulo:
        conn=get_db()
        conn.execute("INSERT INTO tareas (titulo,descripcion,fecha_limite) VALUES (?,?,?)",(titulo,descripcion,fecha_limite))
        conn.commit()
        conn.close()
    return redirect(url_for("index"))

@app.route("/eliminar/<int:id>",methods=["POST"])
def eliminar(id):
    conn=get_db()
    conn.execute("DELETE FROM tareas WHERE id=?",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/completar/<int:id>",methods=["POST"])
def completar(id):
    conn=get_db()
    conn.execute("UPDATE tareas SET estado=CASE WHEN estado='pendiente' THEN 'completada' ELSE 'pendiente' END WHERE id=?",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

init_db()
if __name__=="__main__":
    
    app.run(debug=True)