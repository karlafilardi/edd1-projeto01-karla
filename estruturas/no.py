# Criação do nó da lista encadeada: guarda um chamado e a referência para o próximo nó. 
class No:
    def __init__(self, chamado):
        self.chamado = chamado
        self.proximo = None
        