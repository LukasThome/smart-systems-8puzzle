import heapq
import time


def a_estrela(inicio, heuristica):
    if not inicio.eh_soluvel():
        return None

    tempo_inicio = time.time()

    contador = 0
    h_ini = heuristica(inicio)
    abertos = [(h_ini, 0, contador, inicio, [])]
    fechados = set()
    max_fronteira = 1

    while abertos:
        f, g, _, atual, caminho = heapq.heappop(abertos)

        if atual in fechados:
            continue

        fechados.add(atual)

        if atual.eh_objetivo():
            return {
                "caminho":         caminho,
                "tamanho_caminho": len(caminho),
                "total_visitados": len(fechados),
                "max_fronteira":   max_fronteira,
                "tempo_execucao":  time.time() - tempo_inicio,
                "fronteira":       [no for _, _, _, no, _ in abertos],
                "visitados":       list(fechados),
            }

        for vizinho in atual.vizinhos():
            if vizinho in fechados:
                continue
            novo_g = g + 1
            novo_f = novo_g + heuristica(vizinho)
            contador += 1
            heapq.heappush(abertos, (novo_f, novo_g, contador, vizinho, caminho + [vizinho]))

        if len(abertos) > max_fronteira:
            max_fronteira = len(abertos)

    return None
