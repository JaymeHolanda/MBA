"""Módulo responsável pela entrada e consumo da Advice Slip API."""

import random
import time
import requests
from deep_translator import GoogleTranslator, MyMemoryTranslator
from deep_translator.exceptions import RequestError, TooManyRequests

BASE_URL = "https://api.adviceslip.com/advice"
TOTAL_IDS_CONHECIDOS = 224


def traduzir_para_portugues(texto: str, usar_fallback: bool = False) -> tuple[str, bool]:
    """
    Traduz um texto do inglês para o português usando deep_translator.

    Tenta primeiro o GoogleTranslator (padrão). Caso o servidor retorne
    TooManyRequests (limite de requisições), ativa automaticamente o
    MyMemoryTranslator (também do deep_translator) como alternativa.
    """
    if not usar_fallback:
        try:
            trad = GoogleTranslator(source="english", target="portuguese").translate(texto)
            return trad, False
        except (TooManyRequests, RequestError):
            print(
                "Aviso: GoogleTranslator atingiu o limite de requisições (HTTP 429). "
                "Usando MyMemoryTranslator (deep_translator) como fallback."
            )
            usar_fallback = True

    trad = MyMemoryTranslator(source="en-US", target="pt-BR").translate(texto)
    return trad, usar_fallback


def buscar_conselho_por_id(slip_id: int, session: requests.Session) -> dict | None:
    """Busca um conselho específico na API pelo ID informado."""
    url = f"{BASE_URL}/{slip_id}"
    resposta = session.get(url, timeout=10)
    resposta.raise_for_status()
    dados = resposta.json()

    # A API retorna "message" quando o ID não existe
    if "message" in dados or "slip" not in dados:
        return None

    return dados["slip"]


def buscar_conselhos(quantidade: int = 10) -> list[dict]:
    """
    Consome a Advice Slip API e retorna uma lista com a quantidade
    desejada de conselhos únicos, já traduzidos para o português.

    Usa IDs aleatórios (/advice/{id}) para evitar o cache de 2 segundos
    do endpoint /advice e garantir conselhos sem repetição.
    """
    conselhos = []
    usar_fallback = False
    ids_candidatos = list(range(1, TOTAL_IDS_CONHECIDOS + 1))
    random.shuffle(ids_candidatos)

    with requests.Session() as session:
        for slip_id in ids_candidatos:
            if len(conselhos) >= quantidade:
                break

            try:
                slip = buscar_conselho_por_id(slip_id, session)
                if not slip:
                    continue

                texto_ingles = slip["advice"]
                texto_portugues, usar_fallback = traduzir_para_portugues(
                    texto_ingles, usar_fallback=usar_fallback
                )

                conselhos.append(
                    {
                        "id": slip["id"],
                        "original": texto_ingles,
                        "traduzido": texto_portugues,
                    }
                )
                time.sleep(0.3)
            except requests.RequestException as erro:
                print(f"Aviso: falha ao buscar o conselho #{slip_id}: {erro}")

    return conselhos


if __name__ == "__main__":
    print("Testando a entrada da API (buscando 3 conselhos)...\n")
    for item in buscar_conselhos(quantidade=3):
        print(f"#{item['id']} [PT]: {item['traduzido']}")
        print(f"       [EN]: {item['original']}\n")
