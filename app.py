from flask import Flask, render_template, request, redirect, url_for

from estruturas.fila_prioridade import FilaDePrioridade
from classificador import classificar_chamado

app = Flask(__name__)

fila_prioridade = FilaDePrioridade()
chamado_atendido = None


@app.route("/")
def index():
    return render_template(
        "index.html",
        fila_alta=fila_prioridade.fila_alta.listar(),
        fila_media=fila_prioridade.fila_media.listar(),
        fila_baixa=fila_prioridade.fila_baixa.listar(),
        chamado_atendido=chamado_atendido,
    )


@app.route("/registrar", methods=["POST"])
def registrar_chamado():
    descricao = request.form["descricao"]

    prioridade = classificar_chamado(descricao)

    chamado = {
        "descricao": descricao,
        "prioridade": prioridade
    }

    fila_prioridade.enfileirar(chamado, prioridade)

    return redirect(url_for("index"))


@app.route("/atender", methods=["POST"])
def atender_proximo():
    global chamado_atendido

    chamado_atendido = fila_prioridade.desenfileirar()

    return redirect(url_for("index"))
