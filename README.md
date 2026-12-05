# Help Desk de TI – Triagem Inteligente

Sistema de help desk para uma instituição de ensino. O usuário descreve um problema de TI, uma IA que roda localmente classifica a urgência do chamado e ele entra na fila certa para ser atendido.

## Como funciona

1. O usuário escreve o chamado na interface web.
2. O modelo de IA, rodando no Ollama, classifica o chamado como **ALTA**, **MÉDIA** ou **BAIXA**.
3. O chamado entra na fila da sua prioridade.
4. No atendimento, sai primeiro o chamado da fila ALTA, depois o da MÉDIA e por último o da BAIXA.
5. Dentro de cada fila vale a ordem de chegada: quem chegou primeiro é atendido primeiro (FIFO).

## Objetivo

Praticar os conceitos de Estrutura de Dados I construindo as estruturas na mão, sem usar as implementações prontas do Python. Os nós, a fila encadeada e as filas de prioridade foram feitos do zero, e a IA entra só para classificar os chamados.

## Tecnologias

- **Python**: linguagem de todo o projeto.
- **Flask**: cria a interface web local.
- **HTML e CSS**: montam e estilizam a página.
- **Ollama**: programa que roda o modelo de IA no computador.
- **Phi-3**: modelo que classifica a prioridade dos chamados.

## Organização dos arquivos

    edd1_projeto01_karla/
    │
    ├── estruturas/
    │   ├── no.py
    │   ├── fila.py
    │   └── fila_prioridade.py
    │
    ├── static/
    │   └── style.css
    │
    ├── templates/
    │   └── index.html
    │
    ├── app.py
    ├── classificador.py
    ├── main.py
    ├── requirements.txt
    └── README.md

- `estruturas/`: estruturas de dados feitas na mão.
  - `no.py`: o nó, que guarda um chamado e o ponteiro para o próximo nó.
  - `fila.py`: a fila encadeada (FIFO).
  - `fila_prioridade.py`: as três filas (alta, média e baixa) e a regra de qual atender primeiro.
- `app.py`: rotas do Flask que ligam a interface ao restante do sistema.
- `classificador.py`: envia o chamado ao Ollama e devolve a prioridade.
- `main.py`: inicia o servidor.
- `templates/index.html`: página da interface.
- `static/style.css`: estilo da página.
- `requirements.txt`: bibliotecas Python necessárias.

## Como rodar

1. Instale o [Ollama](https://ollama.com) e baixe o modelo Phi-3:

   ```bash
   ollama pull phi3
   ```

2. Instale as bibliotecas Python:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Com o Ollama em execução, inicie o sistema:

   ```bash
   python main.py
   ```

4. Abra [http://127.0.0.1:5000](http://127.0.0.1:5000) no navegador. Para encerrar, volte ao terminal e pressione `Ctrl + C`.
