# 📲 Automação de Envio de Mensagens no WhatsApp Web

Este projeto automatiza o envio de mensagens personalizadas via **WhatsApp Web**, utilizando dados armazenados em uma planilha Excel.

A automação abre o WhatsApp Web, lê informações da planilha, monta mensagens individualizadas e envia automaticamente para cada contato.

---

## ✨ Funcionalidades
- Carrega contatos de um arquivo **Excel (.xlsx)**.  
- Envia mensagens personalizadas contendo:
  - Nome do cliente  
  - Telefone  
  - Data formatada (dd/mm/yyyy)  
- Acessa cada conversa via URL pré-formatada.  
- Envio automático da mensagem com **pyautogui**.  
- Registra erros no arquivo **error.csv** caso algum envio falhe.

---

## 🛠️ Tecnologias Utilizadas
- **Python 3.x**
- **openpyxl** — leitura de planilhas Excel  
- **urllib.parse.quote** — codificação da mensagem na URL  
- **webbrowser** — abertura de links do WhatsApp Web  
- **pyautogui** — automação de teclado  
- **time.sleep** — controle de tempo entre as ações  

---

## 📁 Estrutura da Planilha

A planilha `name_documment.xlsx` deve conter uma aba chamada **Sheet1**, com as seguintes colunas:

| Nome        | Telefone       | Data de Vencimento |
|-------------|----------------|---------------------|
| João Silva  | 5511999999999  | 2025-11-30          |
| Maria Souza | 5511888888888  | 2025-11-28          |

⚠️ A primeira linha deve conter os títulos das colunas.  
⚠️ A leitura começa **a partir da linha 2**.

---

## ▶️ Como Executar

1. Instale as dependências:
```
pip install openpyxl pyautogui
```
2 - Coloque o arquivo Excel no mesmo diretório do script.
3 - Execute o script:
```
python script.py
```
4 - O WhatsApp Web abrirá automaticamente. Aguarde os tempos de carregamento.

---
### ⚙️ Funcionamento Interno

Abre o WhatsApp Web e aguarda 20 segundos para carregar.

- Lê cada linha da planilha.
- Gera uma mensagem personalizada.
- Codifica a mensagem via quote.
- Abre o link de envio no navegador.
- Aguarda a conversa carregar.
- Envia a mensagem pressionando Enter via pyautogui.
- Fecha a aba com Ctrl + W.
- Em caso de erro, registra o contato em **error.csv.**
---
### 📌 Observações Importantes

- O WhatsApp Web deve permanecer logado durante toda a execução.

- Não use o computador enquanto a automação estiver rodando.

- Ajuste os tempos de sleep() se sua internet for lenta.

- Funciona melhor em navegadores baseados em Chromium (Chrome, Brave, Edge).
