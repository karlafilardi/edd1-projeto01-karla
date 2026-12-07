# Importa a variável "app" do arquivo app.py: a aplicação Flask, com as rotas já definidas
from app import app

# Cria e inicia o servidor web local do Flask 
if __name__ == "__main__":
    app.run(debug=True)
    