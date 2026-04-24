"""
Testes para a exportação de resultados (output.py).

Cobre:
  - Criação de arquivo JSON e TXT
  - Estrutura mínima do JSON (chaves 'frontier' e 'visited')
  - Contagem correta de itens
  - Conteúdo legível no TXT
  - Comportamento com listas vazias
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import json
import pytest
from puzzle import Puzzle
from output import save_results

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


@pytest.fixture
def sample_data():
    frontier = [Puzzle(GOAL), Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))]
    visited  = [Puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8))]
    return frontier, visited


# ---------------------------------------------------------------------------
# Saída JSON
# ---------------------------------------------------------------------------
class TestSaveJson:
    def test_creates_file(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        assert os.path.exists(path)

    def test_file_is_valid_json(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        with open(path) as f:
            data = json.load(f)  # lança se JSON inválido
        assert isinstance(data, dict)

    def test_json_has_frontier_key(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        with open(path) as f:
            data = json.load(f)
        assert "frontier" in data

    def test_json_has_visited_key(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        with open(path) as f:
            data = json.load(f)
        assert "visited" in data

    def test_json_frontier_count(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        with open(path) as f:
            data = json.load(f)
        assert len(data["frontier"]) == 2

    def test_json_visited_count(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        with open(path) as f:
            data = json.load(f)
        assert len(data["visited"]) == 1

    def test_json_states_are_lists(self, sample_data, tmp_path):
        """Cada estado deve ser serializado como lista de 9 inteiros."""
        frontier, visited = sample_data
        path = str(tmp_path / "result.json")
        save_results(frontier, visited, path)
        with open(path) as f:
            data = json.load(f)
        for state in data["frontier"] + data["visited"]:
            assert isinstance(state, list)
            assert len(state) == 9

    def test_json_empty_lists(self, tmp_path):
        """Listas vazias não devem causar erro."""
        path = str(tmp_path / "empty.json")
        save_results([], [], path)
        with open(path) as f:
            data = json.load(f)
        assert data["frontier"] == []
        assert data["visited"]  == []


# ---------------------------------------------------------------------------
# Saída TXT
# ---------------------------------------------------------------------------
class TestSaveTxt:
    def test_creates_file(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.txt")
        save_results(frontier, visited, path)
        assert os.path.exists(path)

    def test_file_has_content(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.txt")
        save_results(frontier, visited, path)
        assert os.path.getsize(path) > 0

    def test_txt_mentions_frontier(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.txt")
        save_results(frontier, visited, path)
        content = open(path).read().lower()
        assert "frontier" in content

    def test_txt_mentions_visited(self, sample_data, tmp_path):
        frontier, visited = sample_data
        path = str(tmp_path / "result.txt")
        save_results(frontier, visited, path)
        content = open(path).read().lower()
        assert "visited" in content

    def test_txt_empty_lists(self, tmp_path):
        """Listas vazias não devem causar erro no TXT."""
        path = str(tmp_path / "empty.txt")
        save_results([], [], path)
        assert os.path.exists(path)
