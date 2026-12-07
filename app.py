# Importa o Flask e as funções usadas para exibir a página, ler o formulário e redirecionar.
from flask import Flask, render_template, request, redirect, url_for

# Importa a fila de prioridade e a função que classifica o chamado.
from estruturas.fila_prioridade import FilaDePrioridade
from classificador import classificar_chamado

# Cria a aplicação Flask.
app = Flask(__name__)

# Fila que guarda os chamados e o último chamado atendido. 
fila_prioridade = FilaDePrioridade()
chamado_atendido = None

# Rota da página inicial: exibe o index.html com as três filas e o chamado atendido.
@app.route("/")
def index():
    return render_template(
        "index.html",
        fila_alta=fila_prioridade.fila_alta.listar(),
        fila_media=fila_prioridade.fila_media.listar(),
        fila_baixa=fila_prioridade.fila_baixa.listar(),
        chamado_atendido=chamado_atendido,
    )

# Rota que recebe o formulário: classifica o chamado com a IA e o coloca na fila.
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

# Rota que atende o próximo chamado, seguindo a regra de prioridade. 
@app.route("/atender", methods=["POST"])
def atender_proximo():
    global chamado_atendido

    chamado_atendido = fila_prioridade.desenfileirar()

    return redirect(url_for("index"))
