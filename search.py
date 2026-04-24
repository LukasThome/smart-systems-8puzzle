"""
Motor de busca A* genérico.

Recebe um estado inicial (Puzzle) e uma função heurística h(puzzle) -> int.
Retorna um dicionário com resultados e estatísticas, ou None se insolúvel.

Estruturas de dados:
  - open_list  : min-heap de (f, g, id_único, puzzle, caminho_até_aqui)
  - closed_set : conjunto de estados já expandidos
"""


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
    raise NotImplementedError
