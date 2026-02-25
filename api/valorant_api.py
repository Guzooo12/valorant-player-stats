import os
import requests
from dotenv import load_dotenv

load_dotenv()


def buscar_partidas(region, nome, tag):
    api_key = os.getenv("VALORANT_API_KEY")

    if not api_key:
        print("Chave da API não encontrada. Verifique o arquivo .env")
        return None

    url = f"https://api.henrikdev.xyz/valorant/v3/matches/{region}/{nome}/{tag}"

    headers = {
        "Authorization": api_key
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Erro ao buscar partidas")
        return None

    return response.json()["data"]