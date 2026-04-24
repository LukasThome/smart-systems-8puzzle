"""
Testes para as 4 heurísticas (heuristics.py).

Propriedades verificadas:
  - h_zero           : sempre retorna 0
  - h_fora_do_lugar  : conta peças fora do lugar (sem contar o vazio)
  - h_manhattan      : soma das distâncias de Manhattan de cada peça
  - h_nao_admissivel : superestima o custo real em estados não-triviais

Admissibilidade: h(n) ≤ custo_real(n)  →  garantido por h_fora_do_lugar e h_manhattan
Dominância    : h_manhattan ≥ h_fora_do_lugar para todo estado (mais informada)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from puzzle import Puzzle
from heuristics import h_zero, h_fora_do_lugar, h_manhattan, h_nao_admissivel

OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# ---------------------------------------------------------------------------
# h_zero — Custo Uniforme
# ---------------------------------------------------------------------------
class TestHZero:
    def test_zero_no_objetivo(self):
        assert h_zero(Puzzle(OBJETIVO)) == 0

    def test_zero_em_qualquer_estado(self):
        assert h_zero(Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))) == 0

    def test_zero_em_estado_dificil(self):
        assert h_zero(Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))) == 0


# ---------------------------------------------------------------------------
# h_fora_do_lugar — Peças Fora do Lugar
# ---------------------------------------------------------------------------
class TestHForaDoLugar:
    def test_zero_no_objetivo(self):
        """No estado objetivo nenhuma peça está fora do lugar."""
        assert h_fora_do_lugar(Puzzle(OBJETIVO)) == 0

    def test_uma_peca_fora(self):
        """
        (1,2,3,4,5,6,7,0,8): peça 8 está no idx 8, objetivo é idx 7.
        Apenas 1 peça fora do lugar.
        """
        assert h_fora_do_lugar(Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))) == 1

    def test_duas_pecas_fora(self):
        """
        (1,2,3,4,5,6,0,7,8): peças 7 e 8 trocadas.
        2 peças fora do lugar.
        """
        assert h_fora_do_lugar(Puzzle((1, 2, 3, 4, 5, 6, 0, 7, 8))) == 2

    def test_vazio_nao_contado(self):
        """O espaço vazio (0) nunca deve ser contado como fora do lugar."""
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        assert h_fora_do_lugar(p) == 8  # 8 peças fora do lugar, 0 não conta

    def test_todas_pecas_fora(self):
        """Tabuleiro invertido: todos os 8 tiles fora do lugar."""
        assert h_fora_do_lugar(Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))) == 8

    def test_retorna_nao_negativo(self):
        for estado in [OBJETIVO, (0, 1, 2, 3, 4, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0)]:
            assert h_fora_do_lugar(Puzzle(estado)) >= 0


# ---------------------------------------------------------------------------
# h_manhattan — Distância de Manhattan
# ---------------------------------------------------------------------------
class TestHManhattan:
    def test_zero_no_objetivo(self):
        """No estado objetivo a distância total é 0."""
        assert h_manhattan(Puzzle(OBJETIVO)) == 0

    def test_um_passo_do_objetivo(self):
        """
        (1,2,3,4,5,6,7,0,8): só peça 8 está errada.
        Peça 8 objetivo=(linha=2,col=1), atual=(linha=2,col=2) → distância=1.
        """
        assert h_manhattan(Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))) == 1

    def test_vazio_nao_contado(self):
        """O espaço vazio não contribui para a soma de Manhattan."""
        assert h_manhattan(Puzzle(OBJETIVO)) == 0

    def test_valor_conhecido_deslocamento_um(self):
        """
        (0,1,2,3,4,5,6,7,8): vazio deslocado para idx 0.
        Cálculo explícito:
          peça1 @ idx1 → obj idx0: |0-0|+|1-0|=1
          peça2 @ idx2 → obj idx1: |0-0|+|2-1|=1
          peça3 @ idx3 → obj idx2: |1-0|+|0-2|=3
          peça4 @ idx4 → obj idx3: |1-1|+|1-0|=1
          peça5 @ idx5 → obj idx4: |1-1|+|2-1|=1
          peça6 @ idx6 → obj idx5: |2-1|+|0-2|=3
          peça7 @ idx7 → obj idx6: |2-2|+|1-0|=1
          peça8 @ idx8 → obj idx7: |2-2|+|2-1|=1
          Total = 12
        """
        assert h_manhattan(Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))) == 12

    def test_domina_fora_do_lugar(self):
        """
        h_manhattan ≥ h_fora_do_lugar para todo estado
        (Manhattan é mais informada / domina Fora do Lugar).
        """
        estados = [
            (1, 2, 3, 4, 5, 6, 0, 7, 8),
            (0, 1, 2, 3, 4, 5, 6, 7, 8),
            (8, 7, 6, 5, 4, 3, 2, 1, 0),
            (1, 2, 3, 4, 0, 5, 6, 7, 8),
        ]
        for estado in estados:
            p = Puzzle(estado)
            assert h_manhattan(p) >= h_fora_do_lugar(p), f"Falhou para {estado}"

    def test_retorna_nao_negativo(self):
        for estado in [OBJETIVO, (0, 1, 2, 3, 4, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0)]:
            assert h_manhattan(Puzzle(estado)) >= 0

    def test_valor_estado_dificil(self):
        """
        (8,7,6,5,4,3,2,1,0):
          idx0=8→obj7(l2c1): |0-2|+|0-1|=3
          idx1=7→obj6(l2c0): |0-2|+|1-0|=3
          idx2=6→obj5(l1c2): |0-1|+|2-2|=1
          idx3=5→obj4(l1c1): |1-1|+|0-1|=1
          idx4=4→obj3(l1c0): |1-1|+|1-0|=1
          idx5=3→obj2(l0c2): |1-0|+|2-2|=1
          idx6=2→obj1(l0c1): |2-0|+|0-1|=3
          idx7=1→obj0(l0c0): |2-0|+|1-0|=3
          Total = 16
        """
        assert h_manhattan(Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))) == 16


# ---------------------------------------------------------------------------
# h_nao_admissivel — Heurística Não Admissível
# ---------------------------------------------------------------------------
class TestHNaoAdmissivel:
    def test_zero_no_objetivo(self):
        """No estado objetivo qualquer heurística deve retornar 0."""
        assert h_nao_admissivel(Puzzle(OBJETIVO)) == 0

    def test_positivo_para_estado_nao_objetivo(self):
        """Para estados não-objetivo deve retornar valor positivo."""
        assert h_nao_admissivel(Puzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))) > 0

    def test_superestima_em_estado_dificil(self):
        """
        Em estados difíceis deve superar h_manhattan
        (custo ótimo conhecido para este estado é 16 movimentos).
        """
        p = Puzzle((8, 7, 6, 5, 4, 3, 2, 1, 0))
        assert h_nao_admissivel(p) > h_manhattan(p)

    def test_maior_ou_igual_a_fora_do_lugar(self):
        p = Puzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
        assert h_nao_admissivel(p) >= h_fora_do_lugar(p)

    def test_retorna_nao_negativo(self):
        for estado in [OBJETIVO, (0, 1, 2, 3, 4, 5, 6, 7, 8), (8, 7, 6, 5, 4, 3, 2, 1, 0)]:
            assert h_nao_admissivel(Puzzle(estado)) >= 0
