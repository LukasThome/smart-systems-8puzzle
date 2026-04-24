"""
Trabalho Prático 1 — Métodos de Busca (8-puzzle)
Disciplina: Sistemas Inteligentes — UFSC

Uso:
  python main.py <estado_inicial> <algoritmo>

  estado_inicial : 9 números separados por espaço (0 = espaço vazio)
  algoritmo      : 1=CustoUniforme  2=A*NãoAdmissível
                   3=A*Misplaced    4=A*Manhattan

Exemplo:
  python main.py "1 2 3 4 5 6 0 7 8" 4
"""

import sys
from puzzle import Puzzle
from heuristics import h_zero, h_non_admissible, h_misplaced, h_manhattan
from search import astar
from output import save_results

HEURISTICS = {
    1: ("Custo Uniforme",      h_zero),
    2: ("A* Não Admissível",   h_non_admissible),
    3: ("A* Misplaced",        h_misplaced),
    4: ("A* Manhattan",        h_manhattan),
}


def print_board(puzzle):
    for i in range(3):
        row = puzzle.state[i*3:(i+1)*3]
        print(" ".join(str(t) if t != 0 else "_" for t in row))


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)

    board = list(map(int, sys.argv[1].split()))
    algo  = int(sys.argv[2])

    if len(board) != 9 or algo not in HEURISTICS:
        print("Entrada inválida.")
        sys.exit(1)

    start = Puzzle(board)
    name, heuristic = HEURISTICS[algo]

    print(f"\nAlgoritmo : {name}")
    print("Estado inicial:")
    print_board(start)

    result = astar(start, heuristic)

    if result is None:
        print("\nEstado insolúvel.")
        sys.exit(0)

    print(f"\nCaminho ({result['path_length']} movimentos):")
    print_board(start)
    for step in result["path"]:
        print("  ↓")
        print_board(step)

    print(f"\nNós visitados    : {result['visited_count']}")
    print(f"Tamanho do caminho: {result['path_length']}")
    print(f"Tempo de execução : {result['exec_time']:.4f}s")
    print(f"Máx. fronteira   : {result['max_frontier_size']}")

    save_results(result.get("frontier", []), result.get("visited", []), "resultado.json")
    print("\nResultado salvo em resultado.json")


if __name__ == "__main__":
    main()
