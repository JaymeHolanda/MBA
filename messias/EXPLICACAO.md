# Explicação Simples do Projeto — Advice Slip API em Português

Este projeto busca **10 conselhos aleatórios** na [Advice Slip API](https://api.adviceslip.com/), traduz cada um do inglês para o português usando a biblioteca `deep-translator` e exibe tudo em uma página **HTML estilizada com CSS**.

---

## Estrutura de Arquivos

```text
messias/
├── api_advice.py      # Entrada separada da API + tradução
├── main.py            # Gera o arquivo index.html com os 10 conselhos
├── style.css          # Estilos visuais (cores, grade e cartões)
├── index.html         # Página final gerada para abrir no navegador
├── requirements.txt   # Bibliotecas Python usadas no projeto
└── EXPLICACAO.md      # Este guia explicativo
```

---

## Como cada arquivo funciona

### 1. `api_advice.py` (Entrada da API e Tradução)
É o arquivo separado responsável apenas por **buscar e traduzir os dados**, mantendo essa lógica isolada da parte visual (HTML/CSS).

- **`traduzir_para_portugues(texto)`**:
  Usa o `GoogleTranslator` da biblioteca `deep_translator`:
  ```python
  trad = GoogleTranslator(source="english", target="portuguese").translate(texto)
  ```
  > **Proteção contra limite de requisições (HTTP 429):** Se o Google Translate limitar temporariamente as requisições (`TooManyRequests`), a função troca automaticamente para o `MyMemoryTranslator` (que também faz parte do `deep_translator`), evitando que o programa quebre.

- **`buscar_conselho_por_id(slip_id, session)`**:
  Faz uma requisição `GET` para `https://api.adviceslip.com/advice/{id}` e devolve o objeto `slip` (contendo `id` e `advice`). Se o ID não existir, a API devolve uma chave `message`, e a função retorna `None` para ignorar esse ID.

- **`buscar_conselhos(quantidade=10)`**:
  1. Cria uma lista embaralhada de IDs (`1` até `224`) para escolher conselhos aleatórios sem repetição.
  2. Busca um por um até completar 10 conselhos válidos.
  3. Traduz cada conselho para o português e devolve uma lista de dicionários no formato:
     ```python
     {
         "id": 42,
         "original": "Texto em inglês...",
         "traduzido": "Texto em português..."
     }
     ```

> **Por que usar `/advice/{id}` em vez de `/advice`?**  
> O endpoint `/advice` guarda o mesmo conselho em cache por **2 segundos**. Buscando por IDs embaralhados (`/advice/{id}`), conseguimos **10 conselhos diferentes** sem precisar travar o programa esperando 2 segundos a cada chamada.

---

### 2. `main.py` (Gerador do HTML)
É o arquivo principal que junta os dados vindos da API com o visual da página:

1. Importa `buscar_conselhos` do arquivo separado `api_advice.py`.
2. Pede **10 conselhos** traduzidos.
3. Usa `montar_cards_html()` para transformar cada conselho em um bloco `<article class="card-conselho">` (usando `html.escape` para evitar que aspas ou caracteres especiais quebrem o HTML).
4. Usa `gerar_html()` para montar a estrutura completa da página ligada ao `style.css` e salva tudo em `index.html`.

---

### 3. `style.css` (Visual da Página)
Define a aparência dos conselhos na tela:
- **Grade responsiva (`display: grid`)**: organiza os 10 cartões automaticamente conforme o tamanho da tela (computador, tablet ou celular).
- **Cartões (`.card-conselho`)**: fundo branco, bordas arredondadas, sombra suave e leve animação ao passar o mouse (`:hover`).
- **Hierarquia visual**: destaca o conselho traduzido em português em fonte maior e exibe o texto original em inglês abaixo, em tom mais suave, para comparação.

---

### 4. `index.html` (Resultado Final)
É gerado automaticamente pelo `main.py`. Basta abrir esse arquivo no navegador (Chrome, Edge, Firefox) para ver os 10 conselhos traduzidos e estilizados. Sempre que quiser **10 novos conselhos**, basta rodar o `main.py` novamente.

---

## Como executar o projeto

No terminal (PowerShell), dentro da pasta `messias`:

```powershell
# 1. Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar as dependências
pip install -r requirements.txt

# 3. Executar o script para buscar, traduzir e gerar o HTML
python main.py

# 4. Abrir a página gerada no navegador padrão
Start-Process .\index.html
```
