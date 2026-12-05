# Passo a Passo: Como o Projeto Foi Feito

Este documento explica, de forma simples e passo a passo, como foi construído o projeto que consome **10 conselhos da [Advice Slip API](https://api.adviceslip.com/)**, traduz cada um do inglês para o português com `deep-translator` e exibe o resultado em uma página **HTML estilizada com CSS**.

---

## Estrutura Final da Pasta

```text
messias/atividade 01/
├── api_advice.py      # Passo 2: entrada da API + tradução
├── style.css          # Passo 3: estilos da página e dos cartões
├── main.py            # Passo 4: junta os dados e gera o index.html
├── index.html         # Passo 5: página HTML final exibida no navegador
├── requirements.txt   # Passo 1: lista de bibliotecas Python usadas
├── .gitignore         # Passo 6: arquivos ignorados no Git (.venv, cache)
└── EXPLICACAO.md      # Este guia passo a passo
```

---

## Passo 1 — Configurar o Ambiente e as Bibliotecas (`requirements.txt`)

Para começar, definimos as duas bibliotecas externas necessárias no arquivo `requirements.txt`:

- **`requests`**: faz as requisições HTTP (`GET`) para buscar os dados na API.
- **`deep-translator`**: traduz os conselhos do inglês para o português.

Criamos um ambiente virtual (`.venv`) para isolar essas bibliotecas do restante do computador e instalamos as dependências:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Passo 2 — Criar a Entrada Separada da API e a Tradução (`api_advice.py`)

Em vez de misturar o acesso à API com a montagem do HTML, isolamos toda a lógica de dados em um arquivo próprio: **`api_advice.py`**.

### 2.1. Como buscamos 10 conselhos sem repetição
A Advice Slip API possui dois endpoints úteis:
- `GET https://api.adviceslip.com/advice` — retorna um conselho aleatório, mas mantém cache de **2 segundos** (chamadas rápidas seguidas repetem o mesmo conselho).
- `GET https://api.adviceslip.com/advice/{id}` — retorna o conselho de um ID específico sem esse bloqueio de cache.

Por isso, fizemos assim:
1. Criamos uma lista com os IDs conhecidos (`1` até `224`) e embaralhamos com `random.shuffle()`.
2. Na função `buscar_conselho_por_id(slip_id, session)`, chamamos `https://api.adviceslip.com/advice/{id}` e lemos o JSON retornado.
3. Se o ID não existir, a API devolve a chave `"message"` em vez de `"slip"`; nesse caso, ignoramos e passamos para o próximo ID até completar **10 conselhos válidos**.

### 2.2. Como traduzimos cada conselho para o português
Na função `traduzir_para_portugues(texto)`, usamos o `GoogleTranslator` da biblioteca `deep_translator`:

```python
from deep_translator import GoogleTranslator

trad = GoogleTranslator(source="english", target="portuguese").translate(texto)
```

> **Detalhe importante (tratamento de erro HTTP 429):**  
> Como o Google Translate pode limitar requisições seguidas retornando `TooManyRequests`, adicionamos um `try/except`: se esse limite acontecer, o código avisa no terminal e troca automaticamente para o `MyMemoryTranslator` (também incluído no `deep_translator`), garantindo que os 10 conselhos sejam traduzidos sem interromper o programa.

### 2.3. O que o arquivo devolve
A função `buscar_conselhos(quantidade=10)` retorna uma lista de 10 dicionários prontos para uso:

```python
{
    "id": 28,
    "original": "When you're looking up at birds flying overhead, keep your mouth closed.",
    "traduzido": "Quando você estiver olhando para os pássaros voando acima de você, mantenha a boca fechada."
}
```

---

## Passo 3 — Estilizar a Página com CSS (`style.css`)

Em seguida, criamos o arquivo **`style.css`** separado para cuidar apenas da aparência visual:

- **Variáveis CSS (`:root`)**: centralizam as cores de fundo, texto, destaque e bordas para facilitar ajustes futuros.
- **Grade responsiva (`.grade-conselhos`)**: usa `display: grid` com `repeat(auto-fit, minmax(300px, 1fr))`, organizando os 10 cartões automaticamente em colunas conforme o tamanho da tela.
- **Cartões (`.card-conselho`)**: dão destaque ao conselho traduzido em português, exibem o número de ordem e o ID da API no topo, e mostram a versão original em inglês na parte inferior em itálico.
- **Interatividade**: leve elevação e mudança na cor da borda ao passar o mouse (`:hover`).

---

## Passo 4 — Montar o Gerador de HTML (`main.py`)

Com a entrada da API e o CSS prontos, criamos o **`main.py`** para unir tudo:

1. **Importa** a função `buscar_conselhos` de `api_advice.py`.
2. **Chama** `buscar_conselhos(quantidade=10)` para obter os 10 conselhos já traduzidos.
3. **Constrói cada cartão** na função `montar_cards_html()`, usando `html.escape()` para proteger aspas e caracteres especiais dentro do HTML.
4. **Monta o documento completo** em `gerar_html()`, ligando o `<link rel="stylesheet" href="style.css">`, adicionando cabeçalho, grade de cartões e rodapé com data/hora da geração.
5. **Salva o resultado** no arquivo `index.html` com codificação `UTF-8`.

---

## Passo 5 — Executar e Visualizar o Resultado (`index.html`)

Ao rodar o script principal:

```powershell
python main.py
```

O Python executa todo o fluxo (consulta a API → traduz os 10 textos → escreve o `index.html`). Depois, basta abrir a página no navegador:

```powershell
Start-Process .\index.html
```

Sempre que quiser gerar **10 novos conselhos**, basta rodar `python main.py` novamente e atualizar a página no navegador.

---

## Passo 6 — Preparar para o Repositório Git (`messias/atividade 01/` e `.gitignore`)

Para publicar o projeto na pasta `messias/atividade 01` do repositório `MBA`:

1. Criamos o arquivo `.gitignore` para não enviar arquivos temporários nem o ambiente virtual (`.venv/` e `__pycache__/`).
2. Organizamos apenas os arquivos fonte e o HTML gerado dentro de `messias/atividade 01/`.
3. Versionamos e enviamos para o GitHub com:

```powershell
git add "messias/atividade 01"
git commit -m "Organiza atividade 01 dentro de messias/atividade 01"
git push -u origin main
```
