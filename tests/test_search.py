"""
Testes para o motor de busca A* (search.py).

Cobre:
  - Caso trivial: já no objetivo
  - 1 e 2 movimentos do objetivo
  - Validade do caminho retornado
  - Estado insolúvel → None
  - Presença de todas as estatísticas
  - Otimalidade (A* com Manhattan encontra o menor caminho)
  - Comparação entre variações: todas admissíveis devem retornar mesmo tamanho_caminho
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from puzzle import Puzzle
from heuristics import h_zero, h_fora_do_lugar, h_manhattan, h_nao_admissivel
from search import a_estrela

OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Estados de teste com profundidade conhecida
ESTADO_PROFUNDIDADE_1 = (1, 2, 3, 4, 5, 6, 7, 0, 8)   # 1 movimento
ESTADO_PROFUNDIDADE_2 = (1, 2, 3, 4, 5, 6, 0, 7, 8)   # 2 movimentos


# ---------------------------------------------------------------------------
# Caso trivial
# ---------------------------------------------------------------------------
class TestJaNoObjetivo:
    def test_retorna_dict_nao_none(self):
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        assert resultado is not None

    def test_caminho_vazio(self):
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        assert resultado["caminho"] == []

    def test_tamanho_caminho_zero(self):
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        assert resultado["tamanho_caminho"] == 0

    def test_total_visitados_um(self):
        """Apenas o estado inicial foi expandido."""
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        assert resultado["total_visitados"] == 1


# ---------------------------------------------------------------------------
# Casos simples (profundidade conhecida)
# ---------------------------------------------------------------------------
class TestBuscaSimples:
    def test_tamanho_caminho_um_movimento(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_1), h_manhattan)
        assert resultado["tamanho_caminho"] == 1

    def test_tamanho_caminho_dois_movimentos(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_manhattan)
        assert resultado["tamanho_caminho"] == 2

    def test_ultimo_estado_eh_objetivo(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_1), h_manhattan)
        assert resultado["caminho"][-1].eh_objetivo()


# ---------------------------------------------------------------------------
# Validade do caminho
# ---------------------------------------------------------------------------
class TestValidadeDoCaminho:
    def test_cada_passo_eh_vizinho_do_anterior(self):
        """
        Percorrendo o caminho, cada estado deve ser vizinho do anterior.
        Isso garante que o caminho é fisicamente válido no tabuleiro.
        """
        inicio = Puzzle(ESTADO_PROFUNDIDADE_2)
        resultado = a_estrela(inicio, h_manhattan)
        atual = inicio
        for proximo in resultado["caminho"]:
            assert proximo in atual.vizinhos(), (
                f"{proximo.estado} não é vizinho de {atual.estado}"
            )
            atual = proximo

    def test_caminho_termina_no_objetivo(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_manhattan)
        assert resultado["caminho"][-1].eh_objetivo()

    def test_tamanho_caminho_corresponde_a_lista(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_manhattan)
        assert resultado["tamanho_caminho"] == len(resultado["caminho"])

    def test_caminho_com_custo_uniforme_eh_valido(self):
        inicio = Puzzle(ESTADO_PROFUNDIDADE_2)
        resultado = a_estrela(inicio, h_zero)
        atual = inicio
        for proximo in resultado["caminho"]:
            assert proximo in atual.vizinhos()
            atual = proximo
        assert atual.eh_objetivo()


# ---------------------------------------------------------------------------
# Estado insolúvel
# ---------------------------------------------------------------------------
class TestInsoluvel:
    def test_insoluvel_retorna_none(self):
        """(2,1,3,...,0) tem 1 inversão → insolúvel."""
        resultado = a_estrela(Puzzle((2, 1, 3, 4, 5, 6, 7, 8, 0)), h_manhattan)
        assert resultado is None

    def test_outro_insoluvel_retorna_none(self):
        p = Puzzle((8, 7, 6, 5, 4, 3, 2, 0, 1))
        if not p.eh_soluvel():
            assert a_estrela(p, h_manhattan) is None


# ---------------------------------------------------------------------------
# Estatísticas
# ---------------------------------------------------------------------------
class TestEstatisticas:
    def test_todas_as_chaves_presentes(self):
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        for chave in ("caminho", "tamanho_caminho", "total_visitados", "max_fronteira", "tempo_execucao"):
            assert chave in resultado, f"Chave '{chave}' ausente no resultado"

    def test_total_visitados_positivo(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_manhattan)
        assert resultado["total_visitados"] >= 1

    def test_max_fronteira_positivo(self):
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_manhattan)
        assert resultado["max_fronteira"] >= 1

    def test_tempo_execucao_nao_negativo(self):
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        assert resultado["tempo_execucao"] >= 0

    def test_tempo_execucao_eh_float(self):
        resultado = a_estrela(Puzzle(OBJETIVO), h_zero)
        assert isinstance(resultado["tempo_execucao"], float)


# ---------------------------------------------------------------------------
# Otimalidade e comparação entre variações
# ---------------------------------------------------------------------------
class TestOtimalidade:
    def test_custo_uniforme_encontra_otimo(self):
        """Custo Uniforme (h=0) é completo e ótimo."""
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_zero)
        assert resultado["tamanho_caminho"] == 2

    def test_fora_do_lugar_encontra_otimo(self):
        """h_fora_do_lugar é admissível → A* ainda encontra solução ótima."""
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_fora_do_lugar)
        assert resultado["tamanho_caminho"] == 2

    def test_manhattan_encontra_otimo(self):
        """h_manhattan é admissível e mais precisa → solução ótima."""
        resultado = a_estrela(Puzzle(ESTADO_PROFUNDIDADE_2), h_manhattan)
        assert resultado["tamanho_caminho"] == 2

    def test_heuristicas_admissiveis_concordam_no_tamanho(self):
        """
        Todas as heurísticas admissíveis devem encontrar o mesmo caminho ótimo.
        (h_nao_admissivel pode encontrar um caminho sub-ótimo.)
        """
        inicio = Puzzle(ESTADO_PROFUNDIDADE_2)
        r_zero       = a_estrela(inicio, h_zero)
        r_fora       = a_estrela(inicio, h_fora_do_lugar)
        r_manhattan  = a_estrela(inicio, h_manhattan)
        assert r_zero["tamanho_caminho"] == r_fora["tamanho_caminho"] == r_manhattan["tamanho_caminho"]

    def test_manhattan_visita_menos_nos_que_fora_do_lugar(self):
        """
        Manhattan é mais informada → expande ≤ nós que Fora do Lugar.
        """
        inicio = Puzzle((1, 2, 3, 4, 5, 0, 7, 8, 6))
        r_fora      = a_estrela(inicio, h_fora_do_lugar)
        r_manhattan = a_estrela(inicio, h_manhattan)
        if r_fora and r_manhattan:
            assert r_manhattan["total_visitados"] <= r_fora["total_visitados"]

    def test_custo_uniforme_visita_mais_nos_que_manhattan(self):
        """Sem heurística, o Custo Uniforme expande muito mais nós."""
        inicio = Puzzle((1, 2, 3, 4, 5, 0, 7, 8, 6))
        r_zero      = a_estrela(inicio, h_zero)
        r_manhattan = a_estrela(inicio, h_manhattan)
        if r_zero and r_manhattan:
            assert r_zero["total_visitados"] >= r_manhattan["total_visitados"]
