from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)


def get_db():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="carnet_devoirs",
        cursorclass=pymysql.cursors.DictCursor,
    )
    return conn


@app.route("/")
def accueil():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM devoirs ORDER BY fait, date_limite")
    devoirs = cur.fetchall()
    conn.close()
    return render_template("index.html", devoirs=devoirs)


@app.route("/ajouter", methods=["POST"])
def ajouter():
    matiere = request.form["matiere"]
    titre = request.form["titre"]
    date_limite = request.form["date_limite"]

    if date_limite == "":
        date_limite = None

    if matiere.strip() != "" and titre.strip() != "":
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO devoirs (matiere, titre, date_limite) VALUES (%s, %s, %s)",
            (matiere, titre, date_limite),
        )
        conn.commit()
        conn.close()
    return redirect("/")


@app.route("/fait/<int:id>")
def fait(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE devoirs SET fait = 1 WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return redirect("/")


@app.route("/supprimer/<int:id>")
def supprimer(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM devoirs WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
