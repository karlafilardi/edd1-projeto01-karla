# Importa a fila encadeada (FIFO), usada para montar cada nível de prioridade. 
from estruturas.fila import Fila

# Fila de prioridade: três filas (alta, média e baixa), atendidas nessa ordem. 
class FilaDePrioridade:
    def __init__(self):
        self.fila_alta = Fila()
        self.fila_media = Fila()
        self.fila_baixa = Fila()

    # Insere o chamado na fila correspondente à sua prioridade.
    def enfileirar(self, chamado, prioridade):
        prioridade = prioridade.upper()

        if prioridade == "ALTA":
            self.fila_alta.enfileirar(chamado)

        elif prioridade == "MÉDIA":
            self.fila_media.enfileirar(chamado)

        elif prioridade == "BAIXA":
            self.fila_baixa.enfileirar(chamado)

        else:
            raise ValueError("Prioridade inválida.")

    # Remove e retorna o próximo chamado: primeiro da fila alta, depois média, depois baixa. 
    def desenfileirar(self):
        if not self.fila_alta.esta_vazia():
            return self.fila_alta.desenfileirar()

        elif not self.fila_media.esta_vazia():
            return self.fila_media.desenfileirar()

        elif not self.fila_baixa.esta_vazia():
            return self.fila_baixa.desenfileirar()

        return None
