from dotenv import load_dotenv
load_dotenv()

from api.valorant_api import buscar_partidas
from services.estatisticas import calcular_medias, agentes_mais_usados


def main():
    region = "br"
    nome = input("Nome do jogador: ")
    tag = input("Tag: ")

    partidas = buscar_partidas(region, nome, tag)

    if not partidas:
        print("Não foi possível buscar as partidas.")
        return

    medias = calcular_medias(partidas, nome)

    if not medias:
        print("Jogador não encontrado nas partidas.")
        return

    print("\n=== Estatísticas médias das partidas recentes ===")
    print(f"Kills: {medias['kills_media']:.2f}")
    print(f"Deaths: {medias['deaths_media']:.2f}")
    print(f"Assists: {medias['assists_media']:.2f}")

    agentes = agentes_mais_usados(partidas, nome)

    if agentes:
        print("\n=== Agentes mais utilizados ===")
        for i, (agente, qtd) in enumerate(agentes, start=1):
            print(f"{i}. {agente} — {qtd} partidas")

    comparar = input("\nDeseja comparar com outro jogador? (s/n): ").lower()

    if comparar != "s":
        print("\nObrigado por usar o comparador de jogadores de Valorant! ")
        return
    nome2 = input("Nome do segundo jogador: ")
    tag2 = input("Tag do segundo jogador: ")

    partidas2 = buscar_partidas(region, nome2, tag2)

    if not partidas2:
        print("Não foi possível buscar as partidas do segundo jogador.")
        return

    medias2 = calcular_medias(partidas2, nome2)

    if not medias2:
        print("Jogador não encontrado nas partidas.")
        return

    print("\n=== Comparação de Jogadores ===")
    print(f"{nome} vs {nome2}\n")

    print(f"Kills médias:   {medias['kills_media']:.2f}  |  {medias2['kills_media']:.2f}")
    print(f"Deaths médias:  {medias['deaths_media']:.2f}  |  {medias2['deaths_media']:.2f}")
    print(f"Assists médias: {medias['assists_media']:.2f}  |  {medias2['assists_media']:.2f}")


if __name__ == "__main__":
    main()