"""
Quatro heurísticas para o 8-puzzle.

Ordem de precisão (menor → maior):
  h_zero < h_misplaced ≤ h_manhattan  (ambas admissíveis)
  h_non_admissible pode superar o custo real (não admissível)
"""

_GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Posição goal de cada peça: _GOAL_POS[k] = (row, col) da peça k
_GOAL_POS = {tile: (i // 3, i % 3) for i, tile in enumerate(_GOAL)}


def h_zero(puzzle):
    """Custo Uniforme: nenhuma heurística (equivale a Dijkstra)."""
    return 0


def h_misplaced(puzzle):
    """
    Heurística admissível simples: conta peças fora do lugar.
    O espaço vazio (0) não é contado.
    Admissível porque cada peça fora do lugar precisa de ao menos 1 movimento.
    """
    return sum(
        1 for i, tile in enumerate(puzzle.state)
        if tile != 0 and tile != _GOAL[i]
    )


def h_manhattan(puzzle):
    """
    Heurística admissível precisa: soma das distâncias de Manhattan de cada peça.
    Distância de Manhattan = |linha_atual - linha_goal| + |col_atual - col_goal|
    O espaço vazio (0) não é contado.
    Admissível porque cada peça precisa de ao menos tantos movimentos quanto sua distância.
    """
    total = 0
    for i, tile in enumerate(puzzle.state):
        if tile == 0:
            continue
        gr, gc = _GOAL_POS[tile]
        cr, cc = i // 3, i % 3
        total += abs(cr - gr) + abs(cc - gc)
    return total


def h_non_admissible(puzzle):
    """
    Heurística NÃO admissível: superestima o custo real.
    Estratégia: misplaced * 3 — claramente acima do custo real em estados não-triviais.
    Pode levar a soluções sub-ótimas, mas expande menos nós.
    """
    return h_misplaced(puzzle) * 3
