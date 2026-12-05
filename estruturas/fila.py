from estruturas.no import No

class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def esta_vazia(self):
        return self.inicio is None

    def enfileirar(self, chamado):
        novo_no = No(chamado)

        if self.esta_vazia():
            self.inicio = novo_no
            self.fim = novo_no
        else:
            self.fim.proximo = novo_no
            self.fim = novo_no

    def desenfileirar(self):
        if self.esta_vazia():
            return None

        chamado = self.inicio.chamado
        self.inicio = self.inicio.proximo

        if self.inicio is None:
            self.fim = None

        return chamado

    def listar(self):
        atual = self.inicio

        while atual is not None:
            yield atual.chamado
            atual = atual.proximo
