_OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)
_POS_OBJETIVO = {peca: (i // 3, i % 3) for i, peca in enumerate(_OBJETIVO)}


def h_zero(puzzle):
    return 0


def h_fora_do_lugar(puzzle):
    return sum(
        1 for i, peca in enumerate(puzzle.estado)
        if peca != 0 and peca != _OBJETIVO[i]
    )


def h_manhattan(puzzle):
    total = 0
    for i, peca in enumerate(puzzle.estado):
        if peca == 0:
            continue
        lin_obj, col_obj = _POS_OBJETIVO[peca]
        lin_atual, col_atual = i // 3, i % 3
        total += abs(lin_atual - lin_obj) + abs(col_atual - col_obj)
    return total


def h_nao_admissivel(puzzle):
    return h_fora_do_lugar(puzzle) * 3
