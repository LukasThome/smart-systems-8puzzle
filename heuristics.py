"""
Quatro heurísticas para o 8-puzzle.

Ordem de precisão (menor → maior):
  h_zero < h_misplaced ≤ h_manhattan  (ambas admissíveis)
  h_non_admissible pode superar o custo real (não admissível)
"""


def h_zero(puzzle):
    """Custo Uniforme: nenhuma heurística (equivale a Dijkstra)."""
    raise NotImplementedError


def h_misplaced(puzzle):
    """
    Heurística admissível simples: conta peças fora do lugar.
    O espaço vazio (0) não é contado.
    Admissível porque cada peça fora do lugar precisa de ao menos 1 movimento.
    """
    raise NotImplementedError


def h_manhattan(puzzle):
    """
    Heurística admissível precisa: soma das distâncias de Manhattan de cada peça.
    Distância de Manhattan = |linha_atual - linha_goal| + |col_atual - col_goal|
    O espaço vazio (0) não é contado.
    Admissível porque cada peça precisa de ao menos tantos movimentos quanto sua distância.
    """
    raise NotImplementedError


def h_non_admissible(puzzle):
    """
    Heurística NÃO admissível: superestima o custo real.
    Estratégia: misplaced * fator > 1 para estados não-goal.
    Pode levar a soluções sub-ótimas, mas expande menos nós.
    """
    raise NotImplementedError
