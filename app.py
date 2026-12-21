"""Diário de Uso de IA - CRUD simples com Flask + SQLite."""
import os
import sqlite3
from datetime import date

from flask import Flask, abort, flash, g, redirect, render_template, request, url_for

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("DIARIO_DB", os.path.join(BASE_DIR, "diario_ia.db"))

app = Flask(__name__)
app.secret_key = "troque-em-producao"

CAMPOS = ["data", "ferramenta", "finalidade", "utilidade", "aprendizado"]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DB_PATH) as db:
        db.execute(
            """CREATE TABLE IF NOT EXISTS registros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                ferramenta TEXT NOT NULL,
                finalidade TEXT NOT NULL,
                utilidade INTEGER NOT NULL,
                aprendizado TEXT NOT NULL DEFAULT ''
            )"""
        )


def validar(form):
    """Valida o formulário. Retorna (dados, erros)."""
    dados = {c: (form.get(c) or "").strip() for c in CAMPOS}
    erros = []

    if not dados["ferramenta"]:
        erros.append("Informe a ferramenta de IA usada.")
    if not dados["finalidade"]:
        erros.append("Descreva para que você usou a IA.")

    try:
        d = date.fromisoformat(dados["data"])
        if d > date.today():
            erros.append("A data não pode estar no futuro.")
    except ValueError:
        erros.append("Data inválida.")

    try:
        dados["utilidade"] = int(dados["utilidade"])
        if not 1 <= dados["utilidade"] <= 5:
            raise ValueError
    except ValueError:
        erros.append("A utilidade deve ser um número de 1 a 5.")

    return dados, erros


def buscar_ou_404(registro_id):
    r = get_db().execute("SELECT * FROM registros WHERE id = ?", (registro_id,)).fetchone()
    if r is None:
        abort(404)
    return r


@app.route("/")
def listar():
    q = (request.args.get("q") or "").strip()
    sql, params = "SELECT * FROM registros", ()
    if q:
        sql += " WHERE ferramenta LIKE ? OR finalidade LIKE ?"
        params = (f"%{q}%", f"%{q}%")
    registros = get_db().execute(sql + " ORDER BY data DESC, id DESC", params).fetchall()
    return render_template("listar.html", registros=registros, q=q)


@app.route("/novo", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        dados, erros = validar(request.form)
        if not erros:
            db = get_db()
            db.execute(
                "INSERT INTO registros (data, ferramenta, finalidade, utilidade, aprendizado) "
                "VALUES (:data, :ferramenta, :finalidade, :utilidade, :aprendizado)",
                dados,
            )
            db.commit()
            flash("Registro cadastrado!", "ok")
            return redirect(url_for("listar"))
        for e in erros:
            flash(e, "erro")
        return render_template("form.html", r=dados, titulo="Novo registro")
    return render_template("form.html", r={"data": date.today().isoformat(), "utilidade": 3}, titulo="Novo registro")


@app.route("/editar/<int:registro_id>", methods=["GET", "POST"])
def editar(registro_id):
    atual = buscar_ou_404(registro_id)
    if request.method == "POST":
        dados, erros = validar(request.form)
        if not erros:
            db = get_db()
            dados["id"] = registro_id
            db.execute(
                "UPDATE registros SET data=:data, ferramenta=:ferramenta, finalidade=:finalidade, "
                "utilidade=:utilidade, aprendizado=:aprendizado WHERE id=:id",
                dados,
            )
            db.commit()
            flash("Registro atualizado!", "ok")
            return redirect(url_for("listar"))
        for e in erros:
            flash(e, "erro")
        return render_template("form.html", r=dados, titulo="Editar registro")
    return render_template("form.html", r=atual, titulo="Editar registro")


@app.route("/excluir/<int:registro_id>", methods=["POST"])
def excluir(registro_id):
    buscar_ou_404(registro_id)
    db = get_db()
    db.execute("DELETE FROM registros WHERE id = ?", (registro_id,))
    db.commit()
    flash("Registro excluído.", "ok")
    return redirect(url_for("listar"))


init_db()

if __name__ == "__main__":
    app.run(debug=True)
