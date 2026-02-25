
def calcular_medias(partidas, nome_jogador):
    total_kills = 0
    total_deaths = 0
    total_assists = 0
    partidas_validas = 0

    if not partidas:
        return None

    for partida in partidas:
        if not partida:
            continue
        players = partida.get("players")
        if not players:
            continue
        all_players = players.get("all_players")
        if not all_players:
            continue

        for jogador in all_players:
            nome = jogador.get("name") or jogador.get("displayName")
            if not nome:
                continue
            if nome.lower() == nome_jogador.lower():
                stats = jogador.get("stats", {})
                total_kills += stats.get("kills", 0)
                total_deaths += stats.get("deaths", 0)
                total_assists += stats.get("assists", 0)
                partidas_validas += 1

    if partidas_validas == 0:
        return None

    return {
        "kills_media": total_kills / partidas_validas,
        "deaths_media": total_deaths / partidas_validas,
        "assists_media": total_assists / partidas_validas
    }
def agentes_mais_usados(partidas, nome_jogador, top_n=3):
    agentes = {}

    if not partidas:
        return None

    for partida in partidas:
        players = partida.get("players", {})
        all_players = players.get("all_players", [])

        for jogador in all_players:
            nome = jogador.get("name") or jogador.get("displayName")
            if not nome:
                continue

            if nome.lower() == nome_jogador.lower():
                character = jogador.get("character")
                if not character:
                    continue

                agentes[character] = agentes.get(character, 0) + 1

    if not agentes:
        return None

    agentes_ordenados = sorted(
        agentes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return agentes_ordenados[:top_n]
