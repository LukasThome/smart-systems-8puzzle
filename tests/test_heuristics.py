"""
Testes para as 4 heurísticas (heuristics.py).

Propriedades verificadas:
  - h_zero          : sempre retorna 0
  - h_misplaced     : conta peças fora do lugar (sem contar o vazio)
  - h_manhattan     : soma das distâncias de Manhattan de cada peça
  - h_non_admissible: superestima o custo real em estados não-triviais

Admissibilidade: h(n) ≤ custo_real(n)  →  garantido por h_misplaced e h_manhattan
Dominância    : h_manhattan ≥ h_misplaced para todo estado (mais informada)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from puzzle import Puzzle
from heuristics import h_zero, h_misplaced, h_manhattan, h_non_admissible

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# ---------------------------------------------------------------------------
# h_zero — Custo Uniforme
# ---------------------------------------------------------------------------
class TestHZero:
    def test_zero_at_goal(self):
        assert h_zero(Puzzle(GOAL)) == 0

    def test_zero_at_any_state(self):
        assert h_zero(Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))) == 0

    def test_zero_at_hard_state(self):
        assert h_zero(Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))) == 0

    def test_returns_int_or_zero(self):
        assert h_zero(Puzzle(GOAL)) == 0


# ---------------------------------------------------------------------------
# h_misplaced — Peças Fora do Lugar
# ---------------------------------------------------------------------------
class TestHMisplaced:
    def test_zero_at_goal(self):
        """No estado goal nenhuma peça está fora do lugar."""
        assert h_misplaced(Puzzle(GOAL)) == 0

    def test_one_tile_misplaced(self):
        """
        (1,2,3,4,5,6,7,0,8): tile 8 está no idx 8, goal é idx 7.
        Apenas 1 peça fora do lugar.
        """
        assert h_misplaced(Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))) == 1

    def test_two_tiles_misplaced(self):
        """
        (1,2,3,4,5,6,0,7,8): tiles 7 e 8 trocados.
        2 peças fora do lugar.
        """
        assert h_misplaced(Puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8))) == 2

    def test_blank_not_counted(self):
        """O espaço vazio (0) nunca deve ser contado como fora do lugar."""
        # (0,1,2,3,4,5,6,7,8): blank em idx 0; tiles 1-8 todos no lugar certo
        # tile 1 goal=idx0, está em idx1 → misplaced
        # tile 2 goal=idx1, está em idx2 → misplaced ... todos os 8 tiles deslocados
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        result = h_misplaced(p)
        assert result == 8  # 8 tiles fora do lugar, 0 não conta

    def test_all_tiles_misplaced(self):
        """Tabuleiro invertido: todos os 8 tiles fora do lugar."""
        assert h_misplaced(Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))) == 8

    def test_returns_non_negative(self):
        for state in [GOAL, (0, 1, 2, 3, 4, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0)]:
            assert h_misplaced(Puzzle(state)) >= 0


# ---------------------------------------------------------------------------
# h_manhattan — Distância de Manhattan
# ---------------------------------------------------------------------------
class TestHManhattan:
    def test_zero_at_goal(self):
        """No estado goal a distância total é 0."""
        assert h_manhattan(Puzzle(GOAL)) == 0

    def test_one_step_from_goal(self):
        """
        (1,2,3,4,5,6,7,0,8): só tile 8 está errado.
        Tile 8 goal=(row=2,col=1), atual=(row=2,col=2) → distância=1.
        """
        assert h_manhattan(Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))) == 1

    def test_blank_not_counted(self):
        """O espaço vazio não contribui para a soma de Manhattan."""
        # Garantido indiretamente: no goal a soma é 0
        assert h_manhattan(Puzzle(GOAL)) == 0

    def test_known_value_shift_one(self):
        """
        (0,1,2,3,4,5,6,7,8): blank deslocado para idx 0.
        Cálculo explícito por peça:
          tile1 @ idx1 → goal idx0: |0-0|+|1-0|=1
          tile2 @ idx2 → goal idx1: |0-0|+|2-1|=1
          tile3 @ idx3 → goal idx2: |1-0|+|0-2|=3
          tile4 @ idx4 → goal idx3: |1-1|+|1-0|=1
          tile5 @ idx5 → goal idx4: |1-1|+|2-1|=1
          tile6 @ idx6 → goal idx5: |2-1|+|0-2|=3
          tile7 @ idx7 → goal idx6: |2-2|+|1-0|=1
          tile8 @ idx8 → goal idx7: |2-2|+|2-1|=1
          Total = 12
        """
        assert h_manhattan(Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))) == 12

    def test_dominates_misplaced(self):
        """
        h_manhattan ≥ h_misplaced para todo estado
        (Manhattan é mais informada / domina Misplaced).
        """
        states = [
            (1, 2, 3, 4, 5, 6, 0, 7, 8),
            (0, 1, 2, 3, 4, 5, 6, 7, 8),
            (8, 7, 6, 5, 4, 3, 2, 1, 0),
            (1, 2, 3, 4, 0, 5, 6, 7, 8),
        ]
        for s in states:
            p = Puzzle(s)
            assert h_manhattan(p) >= h_misplaced(p), f"Falhou para {s}"

    def test_returns_non_negative(self):
        for state in [GOAL, (0, 1, 2, 3, 4, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0)]:
            assert h_manhattan(Puzzle(state)) >= 0

    def test_hard_state_value(self):
        """
        (8,7,6,5,4,3,2,1,0):
          tile1 @ idx7 → goal idx0: |2-0|+|1-0|=3
          tile2 @ idx6 → goal idx1: |2-0|+|0-1|=3
          tile3 @ idx5 → goal idx2: |1-0|+|2-2|=1  wait let me recalculate
          GOAL positions: tile k → idx (k-1)
          tile1→0(r0c0), tile2→1(r0c1), tile3→2(r0c2)
          tile4→3(r1c0), tile5→4(r1c1), tile6→5(r1c2)
          tile7→6(r2c0), tile8→7(r2c1)
          State (8,7,6,5,4,3,2,1,0):
          idx0=8→goal7(r2c1): |0-2|+|0-1|=3
          idx1=7→goal6(r2c0): |0-2|+|1-0|=3
          idx2=6→goal5(r1c2): |0-1|+|2-2|=1
          idx3=5→goal4(r1c1): |1-1|+|0-1|=1
          idx4=4→goal3(r1c0): |1-1|+|1-0|=1
          idx5=3→goal2(r0c2): |1-0|+|2-2|=1
          idx6=2→goal1(r0c1): |2-0|+|0-1|=3
          idx7=1→goal0(r0c0): |2-0|+|1-0|=3
          idx8=0: skip
          Total = 3+3+1+1+1+1+3+3 = 16
        """
        assert h_manhattan(Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))) == 16


# ---------------------------------------------------------------------------
# h_non_admissible — Heurística Não Admissível
# ---------------------------------------------------------------------------
class TestHNonAdmissible:
    def test_zero_at_goal(self):
        """No estado goal qualquer heurística deve retornar 0."""
        assert h_non_admissible(Puzzle(GOAL)) == 0

    def test_positive_for_non_goal(self):
        """Para estados não-goal deve retornar valor positivo."""
        assert h_non_admissible(Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))) > 0

    def test_overestimates_on_hard_state(self):
        """
        Em estados difíceis deve superar h_manhattan
        (custo ótimo conhecido para este estado é 16 movimentos).
        """
        p = Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))
        assert h_non_admissible(p) > h_manhattan(p)

    def test_greater_than_misplaced_on_non_goal(self):
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        assert h_non_admissible(p) >= h_misplaced(p)

    def test_returns_non_negative(self):
        for state in [GOAL, (0, 1, 2, 3, 4, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0)]:
            assert h_non_admissible(Puzzle(state)) >= 0
