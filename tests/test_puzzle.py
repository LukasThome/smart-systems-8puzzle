"""
Testes para a classe Puzzle (puzzle.py).

Cobre:
  - blank_pos()       : encontra o índice do espaço vazio
  - is_goal()         : detecta estado final
  - is_solvable()     : paridade das inversões
  - get_neighbors()   : geração de estados filhos
  - __eq__ / __hash__ : necessários para usar Puzzle em sets e dicts
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from puzzle import Puzzle

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# ---------------------------------------------------------------------------
# blank_pos
# ---------------------------------------------------------------------------
class TestBlankPos:
    def test_blank_at_last_position(self):
        """Estado goal: vazio no índice 8 (canto inferior direito)."""
        assert Puzzle(GOAL).blank_pos() == 8

    def test_blank_at_first_position(self):
        """Vazio no índice 0 (canto superior esquerdo)."""
        assert Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8)).blank_pos() == 0

    def test_blank_at_center(self):
        """Vazio no índice 4 (centro do tabuleiro)."""
        assert Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8)).blank_pos() == 4

    def test_blank_at_middle_edge(self):
        """Vazio no índice 7 (borda inferior central)."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8)).blank_pos() == 7


# ---------------------------------------------------------------------------
# is_goal
# ---------------------------------------------------------------------------
class TestIsGoal:
    def test_goal_state_returns_true(self):
        assert Puzzle(GOAL).is_goal() is True

    def test_one_swap_from_goal_is_false(self):
        """Trocar 8 e 0 — quase no lugar, mas não é goal."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8)).is_goal() is False

    def test_reversed_board_is_false(self):
        assert Puzzle((0, 8, 7, 6, 5, 4, 3, 2, 1)).is_goal() is False

    def test_blank_elsewhere_is_false(self):
        assert Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8)).is_goal() is False


# ---------------------------------------------------------------------------
# is_solvable
# ---------------------------------------------------------------------------
class TestIsSolvable:
    def test_goal_is_solvable(self):
        """Estado goal tem 0 inversões (par) → solúvel."""
        assert Puzzle(GOAL).is_solvable() is True

    def test_one_inversion_unsolvable(self):
        """Trocar 7 e 8 cria 1 inversão (ímpar) → insolúvel."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 8, 7, 0)).is_solvable() is False

    def test_two_inversions_solvable(self):
        """Trocar 1 e 3 (+ reequilibrar) — 2 inversões (par) → solúvel."""
        # (1,2,3,4,5,6,0,7,8): tiles [1,2,3,4,5,6,7,8] → 0 inversões → solúvel
        assert Puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8)).is_solvable() is True

    def test_known_unsolvable(self):
        """Trocar 1 e 2 na posição inicial cria 1 inversão → insolúvel."""
        assert Puzzle((2, 1, 3, 4, 5, 6, 7, 8, 0)).is_solvable() is False

    def test_blank_not_counted_in_inversions(self):
        """O espaço vazio (0) não entra na contagem de inversões."""
        # Se 0 fosse contado erroneamente, mudaria o resultado
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        # tiles sem 0 = [1,2,3,4,5,6,7,8] → 0 inversões → solúvel
        assert p.is_solvable() is True


# ---------------------------------------------------------------------------
# get_neighbors
# ---------------------------------------------------------------------------
class TestGetNeighbors:
    def test_corner_has_two_neighbors(self):
        """Canto sup-esq (idx 0): só RIGHT e DOWN."""
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        assert len(p.get_neighbors()) == 2

    def test_top_edge_has_three_neighbors(self):
        """Borda superior central (idx 1): LEFT, RIGHT, DOWN."""
        p = Puzzle((1, 0, 2, 3, 4, 5, 6, 7, 8))
        assert len(p.get_neighbors()) == 3

    def test_center_has_four_neighbors(self):
        """Centro (idx 4): UP, DOWN, LEFT, RIGHT."""
        p = Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
        assert len(p.get_neighbors()) == 4

    def test_bottom_right_corner_has_two_neighbors(self):
        """Canto inf-dir (idx 8 = goal blank): UP e LEFT."""
        p = Puzzle(GOAL)
        assert len(p.get_neighbors()) == 2

    def test_neighbors_are_puzzle_instances(self):
        """get_neighbors() deve retornar objetos Puzzle."""
        neighbors = Puzzle(GOAL).get_neighbors()
        assert all(isinstance(n, Puzzle) for n in neighbors)

    def test_each_neighbor_differs_by_exactly_two_positions(self):
        """Uma troca = exatamente 2 posições diferentes do pai."""
        p = Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
        for n in p.get_neighbors():
            diffs = sum(a != b for a, b in zip(p.state, n.state))
            assert diffs == 2

    def test_blank_moves_to_neighbor_position(self):
        """Após o movimento, o vazio está onde estava a peça trocada."""
        p = Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))  # blank em 4
        blank_before = p.blank_pos()
        for n in p.get_neighbors():
            # o vazio do filho deve ser adjacente ao vazio do pai
            delta = abs(n.blank_pos() - blank_before)
            assert delta in (1, 3)

    def test_goal_neighbors_are_correct(self):
        """
        GOAL = (1,2,3,4,5,6,7,8,0), blank em idx 8.
        UP  → troca com idx 5 (tile 6) → (1,2,3,4,5,0,7,8,6)
        LEFT→ troca com idx 7 (tile 8) → (1,2,3,4,5,6,7,0,8)
        """
        neighbors = {n.state for n in Puzzle(GOAL).get_neighbors()}
        assert (1, 2, 3, 4, 5, 0, 7, 8, 6) in neighbors
        assert (1, 2, 3, 4, 5, 6, 7, 0, 8) in neighbors

    def test_neighbor_states_have_nine_tiles(self):
        """Todo estado filho deve ter exatamente 9 elementos."""
        for n in Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8)).get_neighbors():
            assert len(n.state) == 9

    def test_neighbor_contains_all_tiles(self):
        """Todo estado filho deve conter as peças 0-8 sem repetição."""
        for n in Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8)).get_neighbors():
            assert sorted(n.state) == list(range(9))


# ---------------------------------------------------------------------------
# __eq__ e __hash__
# ---------------------------------------------------------------------------
class TestEqualityAndHash:
    def test_same_state_equal(self):
        assert Puzzle(GOAL) == Puzzle(GOAL)

    def test_different_state_not_equal(self):
        assert Puzzle(GOAL) != Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))

    def test_usable_in_set(self):
        """Dois Puzzles iguais devem ocupar apenas 1 posição num set."""
        s = {Puzzle(GOAL), Puzzle(GOAL)}
        assert len(s) == 1

    def test_different_puzzles_in_set(self):
        s = {Puzzle(GOAL), Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))}
        assert len(s) == 2

    def test_usable_as_dict_key(self):
        d = {Puzzle(GOAL): "visitado"}
        assert d[Puzzle(GOAL)] == "visitado"

    def test_not_equal_to_non_puzzle(self):
        assert Puzzle(GOAL) != GOAL  # tuple != Puzzle
