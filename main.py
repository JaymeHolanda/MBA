"""Gera o arquivo index.html exibindo 10 conselhos traduzidos da Advice Slip API."""

from datetime import datetime
from html import escape
from pathlib import Path

from api_advice import buscar_conselhos

QUANTIDADE_CONSELHOS = 10
ARQUIVO_SAIDA = Path(__file__).parent / "index.html"


def montar_cards_html(conselhos: list[dict]) -> str:
    """Cria o trecho HTML de cada cartão de conselho."""
    blocos = []

    for indice, conselho in enumerate(conselhos, start=1):
        texto_pt = escape(conselho["traduzido"])
        texto_en = escape(conselho["original"])
        slip_id = conselho["id"]

        bloco = f"""      <article class="card-conselho">
        <div class="card-topo">
          <span class="numero-ordem">Conselho {indice:02d}</span>
          <span class="badge-id">ID #{slip_id}</span>
        </div>
        <p class="texto-traduzido">“{texto_pt}”</p>
        <p class="texto-original">Original (EN): “{texto_en}”</p>
      </article>"""
        blocos.append(bloco)

    return "\n".join(blocos)


def gerar_html(conselhos: list[dict]) -> str:
    """Monta o documento HTML completo conectado ao style.css."""
    cards_html = montar_cards_html(conselhos)
    atualizado_em = datetime.now().strftime("%d/%m/%Y às %H:%M")

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>10 Conselhos — Advice Slip API</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="container">
    <header class="cabecalho">
      <span class="etiqueta">Advice Slip API + Deep Translator</span>
      <h1>10 Conselhos do Dia</h1>
      <p class="subtitulo">
        Conselhos obtidos em tempo real da Advice Slip API e traduzidos
        automaticamente do inglês para o português.
      </p>
    </header>

    <section class="grade-conselhos" aria-label="Lista de 10 conselhos">
{cards_html}
    </section>

    <footer class="rodape">
      <p>
        Dados fornecidos por
        <a href="https://api.adviceslip.com/" target="_blank" rel="noopener noreferrer">
          Advice Slip JSON API
        </a>
        • Gerado em {atualizado_em}
      </p>
    </footer>
  </main>
</body>
</html>
"""


def main() -> None:
    print(f"Buscando e traduzindo {QUANTIDADE_CONSELHOS} conselhos da API...")
    conselhos = buscar_conselhos(quantidade=QUANTIDADE_CONSELHOS)

    if not conselhos:
        print("Não foi possível obter conselhos da API.")
        return

    conteudo_html = gerar_html(conselhos)
    ARQUIVO_SAIDA.write_text(conteudo_html, encoding="utf-8")
    print(f"Sucesso! {len(conselhos)} conselhos salvos em: {ARQUIVO_SAIDA}")


if __name__ == "__main__":
    main()
