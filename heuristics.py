"""
Quatro heurísticas para o 8-puzzle.

Ordem de precisão (menor → maior):
  h_zero < h_fora_do_lugar ≤ h_manhattan  (ambas admissíveis)
  h_nao_admissivel pode superar o custo real (não admissível)
"""

_OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Posição objetivo de cada peça: _POS_OBJETIVO[k] = (linha, coluna) da peça k
_POS_OBJETIVO = {peca: (i // 3, i % 3) for i, peca in enumerate(_OBJETIVO)}


def h_zero(puzzle):
    """Custo Uniforme: nenhuma heurística (equivale a Dijkstra)."""
    return 0


def h_fora_do_lugar(puzzle):
    """
    Heurística admissível simples: conta peças fora do lugar.
    O espaço vazio (0) não é contado.
    Admissível porque cada peça fora do lugar precisa de ao menos 1 movimento.
    """
    return sum(
        1 for i, peca in enumerate(puzzle.estado)
        if peca != 0 and peca != _OBJETIVO[i]
    )


def h_manhattan(puzzle):
    """
    Heurística admissível precisa: soma das distâncias de Manhattan de cada peça.
    Distância de Manhattan = |linha_atual - linha_objetivo| + |col_atual - col_objetivo|
    O espaço vazio (0) não é contado.
    Admissível porque cada peça precisa de ao menos tantos movimentos quanto sua distância.
    """
    total = 0
    for i, peca in enumerate(puzzle.estado):
        if peca == 0:
            continue
        linha_obj, coluna_obj = _POS_OBJETIVO[peca]
        linha_atual, coluna_atual = i // 3, i % 3
        total += abs(linha_atual - linha_obj) + abs(coluna_atual - coluna_obj)
    return total


def h_nao_admissivel(puzzle):
    """
    Heurística NÃO admissível: superestima o custo real.
    Estratégia: fora_do_lugar × 3 — claramente acima do custo real em estados não-triviais.
    Pode levar a soluções sub-ótimas, mas expande menos nós.
    """
    return h_fora_do_lugar(puzzle) * 3
