"""
Motor de busca A* genérico.

Recebe um estado inicial (Puzzle) e uma função heurística h(puzzle) -> int.
Retorna um dicionário com resultados e estatísticas, ou None se insolúvel.

Estruturas de dados:
  - open_list  : min-heap de (f, g, id_único, puzzle, caminho_até_aqui)
  - closed_set : conjunto de estados já expandidos
"""

import heapq
import time


def astar(start, heuristic):
    """
    Executa A* a partir de `start` usando `heuristic`.

    Retorna dict com:
      path             : lista de Puzzles do 1º movimento até o goal
      path_length      : número de movimentos
      visited_count    : total de nós expandidos (saídos da fronteira)
      max_frontier_size: maior tamanho da open_list durante a busca
      exec_time        : tempo em segundos (float)

    Retorna None se o estado inicial for insolúvel.
    """
    if not start.is_solvable():
        return None

    t0 = time.time()

    # Cada entrada: (f, g, tie_breaker, puzzle, path)
    # tie_breaker garante ordem estável quando f e g empatam
    counter = 0
    h0 = heuristic(start)
    open_list = [(h0, 0, counter, start, [])]
    closed_set = set()
    max_frontier = 1

    while open_list:
        f, g, _, current, path = heapq.heappop(open_list)

        if current in closed_set:
            continue

        closed_set.add(current)

        if current.is_goal():
            return {
                "path":              path,
                "path_length":       len(path),
                "visited_count":     len(closed_set),
                "max_frontier_size": max_frontier,
                "exec_time":         time.time() - t0,
                "frontier":          [node for _, _, _, node, _ in open_list],
                "visited":           list(closed_set),
            }

        for neighbor in current.get_neighbors():
            if neighbor in closed_set:
                continue
            new_g = g + 1
            new_f = new_g + heuristic(neighbor)
            counter += 1
            heapq.heappush(open_list, (new_f, new_g, counter, neighbor, path + [neighbor]))

        if len(open_list) > max_frontier:
            max_frontier = len(open_list)

    return None  # fronteira esgotada sem solução
