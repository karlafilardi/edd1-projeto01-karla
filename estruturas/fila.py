# Importa o nó usado para montar a lista encadeada. 
from estruturas.no import No

# Criação da fila encadeada (FIFO): o primeiro chamado a entrar é o primeiro a sair.
class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None

     # Retorna True se a fila não tem nenhum nó. 
    def esta_vazia(self):
        return self.inicio is None

    # Insere um chamado no final da fila. 
    def enfileirar(self, chamado):
        novo_no = No(chamado)

        if self.esta_vazia():
            self.inicio = novo_no
            self.fim = novo_no
        else:
            self.fim.proximo = novo_no
            self.fim = novo_no

    # Remove o chamado do início da fila e o retorna. 
    def desenfileirar(self):
        if self.esta_vazia():
            return None

        chamado = self.inicio.chamado
        self.inicio = self.inicio.proximo

        if self.inicio is None:
            self.fim = None

        return chamado

    # Percorre a fila do início ao fim, devolvendo um chamado por vez. 
    def listar(self):
        atual = self.inicio

        while atual is not None:
            yield atual.chamado
            atual = atual.proximo
