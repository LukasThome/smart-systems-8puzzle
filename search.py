"""
Motor de busca A* genérico.

Recebe um estado inicial (Puzzle) e uma função heurística h(puzzle) -> int.
Retorna um dicionário com resultados e estatísticas, ou None se insolúvel.

Estruturas de dados:
  - lista_abertos : min-heap de (f, g, contador, puzzle, caminho_ate_aqui)
  - fechados      : conjunto de estados já expandidos
"""

import heapq
import time


def a_estrela(inicio, heuristica):
    """
    Executa A* a partir de `inicio` usando `heuristica`.

    Retorna dict com:
      caminho          : lista de Puzzles do 1º movimento até o objetivo
      tamanho_caminho  : número de movimentos
      total_visitados  : total de nós expandidos (saídos da fronteira)
      max_fronteira    : maior tamanho da lista_abertos durante a busca
      tempo_execucao   : tempo em segundos (float)

    Retorna None se o estado inicial for insolúvel.
    """
    if not inicio.eh_soluvel():
        return None

    tempo_inicio = time.time()

    # Cada entrada: (f, g, contador, puzzle, caminho)
    # contador garante ordem estável quando f e g empatam
    contador = 0
    h_inicial = heuristica(inicio)
    lista_abertos = [(h_inicial, 0, contador, inicio, [])]
    fechados = set()
    max_fronteira = 1

    while lista_abertos:
        f, g, _, atual, caminho = heapq.heappop(lista_abertos)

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
                "fronteira":       [no for _, _, _, no, _ in lista_abertos],
                "visitados":       list(fechados),
            }

        for vizinho in atual.vizinhos():
            if vizinho in fechados:
                continue
            novo_g = g + 1
            novo_f = novo_g + heuristica(vizinho)
            contador += 1
            heapq.heappush(
                lista_abertos,
                (novo_f, novo_g, contador, vizinho, caminho + [vizinho])
            )

        if len(lista_abertos) > max_fronteira:
            max_fronteira = len(lista_abertos)

    return None  # fronteira esgotada sem solução
