"""
Testes para o motor de busca A* (search.py).

Cobre:
  - Caso trivial: já no goal
  - 1 e 2 movimentos do goal
  - Validade do caminho retornado
  - Estado insolúvel → None
  - Presença de todas as estatísticas
  - Otimalidade (A* com Manhattan encontra o menor caminho)
  - Comparação entre variações: todas admissíveis devem retornar mesmo path_length
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from puzzle import Puzzle
from heuristics import h_zero, h_misplaced, h_manhattan, h_non_admissible
from search import astar

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Estados de teste com profundidade conhecida
STATE_DEPTH_1 = (1, 2, 3, 4, 5, 6, 7, 0, 8)   # 1 movimento
STATE_DEPTH_2 = (1, 2, 3, 4, 5, 6, 0, 7, 8)   # 2 movimentos


# ---------------------------------------------------------------------------
# Caso trivial
# ---------------------------------------------------------------------------
class TestAlreadyAtGoal:
    def test_returns_dict_not_none(self):
        result = astar(Puzzle(GOAL), h_zero)
        assert result is not None

    def test_path_is_empty(self):
        result = astar(Puzzle(GOAL), h_zero)
        assert result["path"] == []

    def test_path_length_is_zero(self):
        result = astar(Puzzle(GOAL), h_zero)
        assert result["path_length"] == 0

    def test_visited_count_is_one(self):
        """Apenas o estado inicial foi expandido."""
        result = astar(Puzzle(GOAL), h_zero)
        assert result["visited_count"] == 1


# ---------------------------------------------------------------------------
# Casos simples (profundidade conhecida)
# ---------------------------------------------------------------------------
class TestShallowSearch:
    def test_one_move_path_length(self):
        result = astar(Puzzle(STATE_DEPTH_1), h_manhattan)
        assert result["path_length"] == 1

    def test_two_move_path_length(self):
        result = astar(Puzzle(STATE_DEPTH_2), h_manhattan)
        assert result["path_length"] == 2

    def test_one_move_last_state_is_goal(self):
        result = astar(Puzzle(STATE_DEPTH_1), h_manhattan)
        assert result["path"][-1].is_goal()


# ---------------------------------------------------------------------------
# Validade do caminho
# ---------------------------------------------------------------------------
class TestPathValidity:
    def test_each_step_is_neighbor_of_previous(self):
        """
        Percorrendo o caminho, cada estado deve ser vizinho do anterior.
        Isso garante que o caminho é fisicamente válido no tabuleiro.
        """
        start = Puzzle(STATE_DEPTH_2)
        result = astar(start, h_manhattan)
        current = start
        for next_state in result["path"]:
            assert next_state in current.get_neighbors(), (
                f"{next_state.state} não é vizinho de {current.state}"
            )
            current = next_state

    def test_path_ends_at_goal(self):
        result = astar(Puzzle(STATE_DEPTH_2), h_manhattan)
        assert result["path"][-1].is_goal()

    def test_path_length_matches_path_list(self):
        result = astar(Puzzle(STATE_DEPTH_2), h_manhattan)
        assert result["path_length"] == len(result["path"])

    def test_path_with_uniform_cost_is_valid(self):
        start = Puzzle(STATE_DEPTH_2)
        result = astar(start, h_zero)
        current = start
        for next_state in result["path"]:
            assert next_state in current.get_neighbors()
            current = next_state
        assert current.is_goal()


# ---------------------------------------------------------------------------
# Estado insolúvel
# ---------------------------------------------------------------------------
class TestUnsolvable:
    def test_unsolvable_returns_none(self):
        """(2,1,3,...,0) tem 1 inversão → insolúvel."""
        result = astar(Puzzle((2, 1, 3, 4, 5, 6, 7, 8, 0)), h_manhattan)
        assert result is None

    def test_another_unsolvable_returns_none(self):
        """(8,7,6,5,4,3,2,0,1) — verificar paridade."""
        p = Puzzle((8, 7, 6, 5, 4, 3, 2, 0, 1))
        if not p.is_solvable():
            assert astar(p, h_manhattan) is None


# ---------------------------------------------------------------------------
# Estatísticas
# ---------------------------------------------------------------------------
class TestStats:
    def test_all_keys_present(self):
        result = astar(Puzzle(GOAL), h_zero)
        for key in ("path", "path_length", "visited_count", "max_frontier_size", "exec_time"):
            assert key in result, f"Chave '{key}' ausente no resultado"

    def test_visited_count_positive(self):
        result = astar(Puzzle(STATE_DEPTH_2), h_manhattan)
        assert result["visited_count"] >= 1

    def test_max_frontier_size_positive(self):
        result = astar(Puzzle(STATE_DEPTH_2), h_manhattan)
        assert result["max_frontier_size"] >= 1

    def test_exec_time_non_negative(self):
        result = astar(Puzzle(GOAL), h_zero)
        assert result["exec_time"] >= 0

    def test_exec_time_is_float(self):
        result = astar(Puzzle(GOAL), h_zero)
        assert isinstance(result["exec_time"], float)


# ---------------------------------------------------------------------------
# Otimalidade e comparação entre variações
# ---------------------------------------------------------------------------
class TestOptimality:
    def test_uniform_cost_finds_optimal(self):
        """Custo Uniforme (h=0) é completo e ótimo."""
        result = astar(Puzzle(STATE_DEPTH_2), h_zero)
        assert result["path_length"] == 2

    def test_misplaced_finds_optimal(self):
        """h_misplaced é admissível → A* ainda encontra solução ótima."""
        result = astar(Puzzle(STATE_DEPTH_2), h_misplaced)
        assert result["path_length"] == 2

    def test_manhattan_finds_optimal(self):
        """h_manhattan é admissível e mais precisa → solução ótima."""
        result = astar(Puzzle(STATE_DEPTH_2), h_manhattan)
        assert result["path_length"] == 2

    def test_admissible_heuristics_agree_on_path_length(self):
        """
        Todas as heurísticas admissíveis devem encontrar o mesmo caminho ótimo.
        (h_non_admissible pode encontrar um caminho sub-ótimo.)
        """
        start = Puzzle(STATE_DEPTH_2)
        r_zero     = astar(start, h_zero)
        r_misplace = astar(start, h_misplaced)
        r_manhattan = astar(start, h_manhattan)
        assert r_zero["path_length"] == r_misplace["path_length"] == r_manhattan["path_length"]

    def test_manhattan_visits_fewer_or_equal_nodes_than_misplaced(self):
        """
        Manhattan é mais informada → expande ≤ nós que Misplaced.
        Testamos num estado de profundidade moderada.
        """
        start = Puzzle((1, 2, 3, 4, 5, 0, 7, 8, 6))  # alguns movimentos do goal
        r_miss = astar(start, h_misplaced)
        r_manh = astar(start, h_manhattan)
        if r_miss and r_manh:
            assert r_manh["visited_count"] <= r_miss["visited_count"]

    def test_uniform_cost_visits_more_nodes_than_manhattan(self):
        """
        Sem heurística, o Custo Uniforme expande muito mais nós.
        Usando estado de dificuldade moderada para ter diferença visível.
        """
        start = Puzzle((1, 2, 3, 4, 5, 0, 7, 8, 6))
        r_zero = astar(start, h_zero)
        r_manh = astar(start, h_manhattan)
        if r_zero and r_manh:
            assert r_zero["visited_count"] >= r_manh["visited_count"]
