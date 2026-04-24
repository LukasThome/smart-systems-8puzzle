"""
Trabalho Prático 1 — Métodos de Busca (8-puzzle)
Disciplina: Sistemas Inteligentes — UFSC

Uso:
  python3 main.py <estado_inicial> <algoritmo>

  estado_inicial : 9 números separados por espaço (0 = espaço vazio)
  algoritmo      : 1=CustoUniforme  2=A*NãoAdmissível
                   3=A*ForaDoLugar  4=A*Manhattan

Exemplo:
  python3 main.py "1 2 3 4 5 6 0 7 8" 4
"""

import sys
from puzzle import Puzzle
from heuristics import h_zero, h_nao_admissivel, h_fora_do_lugar, h_manhattan
from search import a_estrela
from output import salvar_resultado

HEURISTICAS = {
    1: ("Custo Uniforme",      h_zero),
    2: ("A* Não Admissível",   h_nao_admissivel),
    3: ("A* Fora do Lugar",    h_fora_do_lugar),
    4: ("A* Manhattan",        h_manhattan),
}


def imprimir_tabuleiro(puzzle):
    for i in range(3):
        linha = puzzle.estado[i*3:(i+1)*3]
        print(" ".join(str(t) if t != 0 else "_" for t in linha))


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)

    tabuleiro = list(map(int, sys.argv[1].split()))
    num_algoritmo = int(sys.argv[2])

    if len(tabuleiro) != 9 or num_algoritmo not in HEURISTICAS:
        print("Entrada inválida.")
        sys.exit(1)

    inicio = Puzzle(tabuleiro)
    nome, heuristica = HEURISTICAS[num_algoritmo]

    print(f"\nAlgoritmo : {nome}")
    print("Estado inicial:")
    imprimir_tabuleiro(inicio)

    resultado = a_estrela(inicio, heuristica)

    if resultado is None:
        print("\nEstado insolúvel.")
        sys.exit(0)

    print(f"\nCaminho ({resultado['tamanho_caminho']} movimentos):")
    imprimir_tabuleiro(inicio)
    for passo in resultado["caminho"]:
        print("  ↓")
        imprimir_tabuleiro(passo)

    print(f"\nNós visitados    : {resultado['total_visitados']}")
    print(f"Tamanho do caminho: {resultado['tamanho_caminho']}")
    print(f"Tempo de execução : {resultado['tempo_execucao']:.4f}s")
    print(f"Máx. fronteira   : {resultado['max_fronteira']}")

    salvar_resultado(resultado.get("fronteira", []), resultado.get("visitados", []), "resultado.json")
    print("\nResultado salvo em resultado.json")


if __name__ == "__main__":
    main()
