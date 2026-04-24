"""
Testes para a classe Puzzle (puzzle.py).

Cobre:
  - pos_vazio()    : encontra o índice do espaço vazio
  - eh_objetivo()  : detecta estado final
  - eh_soluvel()   : paridade das inversões
  - vizinhos()     : geração de estados filhos
  - __eq__ / __hash__ : necessários para usar Puzzle em sets e dicts
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from puzzle import Puzzle

OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# ---------------------------------------------------------------------------
# pos_vazio
# ---------------------------------------------------------------------------
class TestPosVazio:
    def test_vazio_na_ultima_posicao(self):
        """Estado objetivo: vazio no índice 8 (canto inferior direito)."""
        assert Puzzle(OBJETIVO).pos_vazio() == 8

    def test_vazio_na_primeira_posicao(self):
        """Vazio no índice 0 (canto superior esquerdo)."""
        assert Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8)).pos_vazio() == 0

    def test_vazio_no_centro(self):
        """Vazio no índice 4 (centro do tabuleiro)."""
        assert Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8)).pos_vazio() == 4

    def test_vazio_na_borda_inferior(self):
        """Vazio no índice 7 (borda inferior central)."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8)).pos_vazio() == 7


# ---------------------------------------------------------------------------
# eh_objetivo
# ---------------------------------------------------------------------------
class TestEhObjetivo:
    def test_estado_objetivo_retorna_verdadeiro(self):
        assert Puzzle(OBJETIVO).eh_objetivo() is True

    def test_uma_troca_do_objetivo_eh_falso(self):
        """Trocar 8 e 0 — quase no lugar, mas não é objetivo."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8)).eh_objetivo() is False

    def test_tabuleiro_invertido_eh_falso(self):
        assert Puzzle((0, 8, 7, 6, 5, 4, 3, 2, 1)).eh_objetivo() is False

    def test_vazio_em_outra_posicao_eh_falso(self):
        assert Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8)).eh_objetivo() is False


# ---------------------------------------------------------------------------
# eh_soluvel
# ---------------------------------------------------------------------------
class TestEhSoluvel:
    def test_objetivo_eh_soluvel(self):
        """Estado objetivo tem 0 inversões (par) → solúvel."""
        assert Puzzle(OBJETIVO).eh_soluvel() is True

    def test_uma_inversao_eh_insoluvel(self):
        """Trocar 7 e 8 cria 1 inversão (ímpar) → insolúvel."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 8, 7, 0)).eh_soluvel() is False

    def test_duas_inversoes_eh_soluvel(self):
        """Dois movimentos do objetivo — 0 inversões → solúvel."""
        assert Puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8)).eh_soluvel() is True

    def test_inversao_conhecida_insoluvel(self):
        """Trocar 1 e 2 na posição inicial cria 1 inversão → insolúvel."""
        assert Puzzle((2, 1, 3, 4, 5, 6, 7, 8, 0)).eh_soluvel() is False

    def test_vazio_nao_conta_nas_inversoes(self):
        """O espaço vazio (0) não entra na contagem de inversões."""
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        assert p.eh_soluvel() is True


# ---------------------------------------------------------------------------
# vizinhos
# ---------------------------------------------------------------------------
class TestVizinhos:
    def test_canto_tem_dois_vizinhos(self):
        """Canto sup-esq (idx 0): só DIREITA e BAIXO."""
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        assert len(p.vizinhos()) == 2

    def test_borda_superior_tem_tres_vizinhos(self):
        """Borda superior central (idx 1): ESQUERDA, DIREITA, BAIXO."""
        p = Puzzle((1, 0, 2, 3, 4, 5, 6, 7, 8))
        assert len(p.vizinhos()) == 3

    def test_centro_tem_quatro_vizinhos(self):
        """Centro (idx 4): CIMA, BAIXO, ESQUERDA, DIREITA."""
        p = Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
        assert len(p.vizinhos()) == 4

    def test_canto_inferior_direito_tem_dois_vizinhos(self):
        """Canto inf-dir (idx 8 = vazio do objetivo): CIMA e ESQUERDA."""
        p = Puzzle(OBJETIVO)
        assert len(p.vizinhos()) == 2

    def test_vizinhos_sao_instancias_de_puzzle(self):
        """vizinhos() deve retornar objetos Puzzle."""
        resultado = Puzzle(OBJETIVO).vizinhos()
        assert all(isinstance(v, Puzzle) for v in resultado)

    def test_cada_vizinho_difere_em_exatamente_duas_posicoes(self):
        """Uma troca = exatamente 2 posições diferentes do pai."""
        p = Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
        for vizinho in p.vizinhos():
            diferencas = sum(a != b for a, b in zip(p.estado, vizinho.estado))
            assert diferencas == 2

    def test_vazio_move_para_posicao_adjacente(self):
        """Após o movimento, o vazio está onde estava a peça trocada."""
        p = Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))  # vazio em 4
        pos_antes = p.pos_vazio()
        for vizinho in p.vizinhos():
            delta = abs(vizinho.pos_vazio() - pos_antes)
            assert delta in (1, 3)

    def test_vizinhos_do_objetivo_corretos(self):
        """
        OBJETIVO = (1,2,3,4,5,6,7,8,0), vazio em idx 8.
        CIMA     → troca com idx 5 (peça 6) → (1,2,3,4,5,0,7,8,6)
        ESQUERDA → troca com idx 7 (peça 8) → (1,2,3,4,5,6,7,0,8)
        """
        estados_vizinhos = {v.estado for v in Puzzle(OBJETIVO).vizinhos()}
        assert (1, 2, 3, 4, 5, 0, 7, 8, 6) in estados_vizinhos
        assert (1, 2, 3, 4, 5, 6, 7, 0, 8) in estados_vizinhos

    def test_vizinhos_tem_nove_elementos(self):
        """Todo estado vizinho deve ter exatamente 9 elementos."""
        for vizinho in Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8)).vizinhos():
            assert len(vizinho.estado) == 9

    def test_vizinhos_contem_todas_as_pecas(self):
        """Todo estado vizinho deve conter as peças 0–8 sem repetição."""
        for vizinho in Puzzle((1, 2, 3, 4, 0, 5, 6, 7, 8)).vizinhos():
            assert sorted(vizinho.estado) == list(range(9))


# ---------------------------------------------------------------------------
# __eq__ e __hash__
# ---------------------------------------------------------------------------
class TestIgualdadeEHash:
    def test_mesmo_estado_igual(self):
        assert Puzzle(OBJETIVO) == Puzzle(OBJETIVO)

    def test_estado_diferente_nao_igual(self):
        assert Puzzle(OBJETIVO) != Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))

    def test_utilizavel_em_set(self):
        """Dois Puzzles iguais devem ocupar apenas 1 posição num set."""
        conjunto = {Puzzle(OBJETIVO), Puzzle(OBJETIVO)}
        assert len(conjunto) == 1

    def test_puzzles_diferentes_em_set(self):
        conjunto = {Puzzle(OBJETIVO), Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))}
        assert len(conjunto) == 2

    def test_utilizavel_como_chave_de_dict(self):
        dicionario = {Puzzle(OBJETIVO): "visitado"}
        assert dicionario[Puzzle(OBJETIVO)] == "visitado"

    def test_nao_igual_a_nao_puzzle(self):
        assert Puzzle(OBJETIVO) != OBJETIVO
