# Importa a biblioteca ollama, que permite ao Python se comunicar com o Ollama.
import ollama

# Recebe a descrição do chamado, envia ao modelo de IA (Phi-3) por meio do Ollama e retorna a prioridade: "ALTA", "MÉDIA" ou 
# "BAIXA".
def classificar_chamado(descricao):
    # Monta o prompt enviado ao modelo.
    prompt = f"""
    Você classifica chamados de suporte de TI de uma instituição de ensino
    em três níveis de prioridade.

    ALTA: afeta muitas pessoas ou impede atividades essenciais da instituição
    (internet ou sistema fora do ar para todos, laboratório parado,
    servidor caído, aula ou prova prejudicada).

    MÉDIA: afeta uma pessoa ou um equipamento, mas existe alternativa
    ou o trabalho continua parcialmente (um computador que não liga,
    uma impressora com defeito, um programa que trava).

    BAIXA: dúvidas, pedidos simples ou melhorias, sem prejuízo às atividades
    (trocar senha, instalar programa, pedir um acessório).

    Exemplos:
    Chamado: Os sistemas da secretaria estão fora do ar para todos.
    Prioridade: ALTA

    Chamado: O computador da minha mesa não liga.
    Prioridade: MÉDIA

    Chamado: Como faço para trocar minha senha do e-mail?
    Prioridade: BAIXA

    Responda somente com uma palavra: ALTA, MÉDIA ou BAIXA.

    Chamado: {descricao}
    Prioridade:"""

# Envia o prompt ao modelo phi3.
    resposta = ollama.generate(
        model="phi3:latest",
        prompt=prompt,
        options={"num_predict": 10, "temperature": 0}
    )

# Pega o texto da resposta e converte para maiúsculas
    texto = resposta.response.upper()

# Identifica a prioridade no texto devolvido pelo modelo. 
    if "ALTA" in texto:
        prioridade = "ALTA"
    elif "MÉDIA" in texto or "MEDIA" in texto:
        prioridade = "MÉDIA"
    elif "BAIXA" in texto:
        prioridade = "BAIXA"
    else:
        raise ValueError(f"A IA retornou uma classificação inválida: {texto}")

    return prioridade
