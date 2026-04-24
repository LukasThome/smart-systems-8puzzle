"""
Testes para a exportação de resultados (output.py).

Cobre:
  - Criação de arquivo JSON e TXT
  - Estrutura mínima do JSON (chaves 'fronteira' e 'visitados')
  - Contagem correta de itens
  - Conteúdo legível no TXT
  - Comportamento com listas vazias
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import json
import pytest
from puzzle import Puzzle
from output import salvar_resultado

OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)


@pytest.fixture
def dados_exemplo():
    fronteira = [Puzzle(OBJETIVO), Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))]
    visitados  = [Puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8))]
    return fronteira, visitados


# ---------------------------------------------------------------------------
# Saída JSON
# ---------------------------------------------------------------------------
class TestSalvarJson:
    def test_cria_arquivo(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        assert os.path.exists(caminho)

    def test_arquivo_json_valido(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        with open(caminho) as arq:
            dados = json.load(arq)  # lança se JSON inválido
        assert isinstance(dados, dict)

    def test_json_tem_chave_fronteira(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        with open(caminho) as arq:
            dados = json.load(arq)
        assert "fronteira" in dados

    def test_json_tem_chave_visitados(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        with open(caminho) as arq:
            dados = json.load(arq)
        assert "visitados" in dados

    def test_json_contagem_fronteira(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        with open(caminho) as arq:
            dados = json.load(arq)
        assert len(dados["fronteira"]) == 2

    def test_json_contagem_visitados(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        with open(caminho) as arq:
            dados = json.load(arq)
        assert len(dados["visitados"]) == 1

    def test_json_estados_sao_listas(self, dados_exemplo, tmp_path):
        """Cada estado deve ser serializado como lista de 9 inteiros."""
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.json")
        salvar_resultado(fronteira, visitados, caminho)
        with open(caminho) as arq:
            dados = json.load(arq)
        for estado in dados["fronteira"] + dados["visitados"]:
            assert isinstance(estado, list)
            assert len(estado) == 9

    def test_json_listas_vazias(self, tmp_path):
        """Listas vazias não devem causar erro."""
        caminho = str(tmp_path / "vazio.json")
        salvar_resultado([], [], caminho)
        with open(caminho) as arq:
            dados = json.load(arq)
        assert dados["fronteira"] == []
        assert dados["visitados"] == []


# ---------------------------------------------------------------------------
# Saída TXT
# ---------------------------------------------------------------------------
class TestSalvarTxt:
    def test_cria_arquivo(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.txt")
        salvar_resultado(fronteira, visitados, caminho)
        assert os.path.exists(caminho)

    def test_arquivo_tem_conteudo(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.txt")
        salvar_resultado(fronteira, visitados, caminho)
        assert os.path.getsize(caminho) > 0

    def test_txt_menciona_fronteira(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.txt")
        salvar_resultado(fronteira, visitados, caminho)
        conteudo = open(caminho).read().lower()
        assert "fronteira" in conteudo

    def test_txt_menciona_visitados(self, dados_exemplo, tmp_path):
        fronteira, visitados = dados_exemplo
        caminho = str(tmp_path / "resultado.txt")
        salvar_resultado(fronteira, visitados, caminho)
        conteudo = open(caminho).read().lower()
        assert "visitados" in conteudo

    def test_txt_listas_vazias(self, tmp_path):
        """Listas vazias não devem causar erro no TXT."""
        caminho = str(tmp_path / "vazio.txt")
        salvar_resultado([], [], caminho)
        assert os.path.exists(caminho)
