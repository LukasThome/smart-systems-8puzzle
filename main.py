import sys
from puzzle import Puzzle
from heuristics import h_zero, h_nao_admissivel, h_fora_do_lugar, h_manhattan
from search import a_estrela
from output import salvar_resultado

HEURISTICAS = {
    1: ("Custo Uniforme",      h_zero),
    2: ("A* Nao Admissivel",   h_nao_admissivel),
    3: ("A* Fora do Lugar",    h_fora_do_lugar),
    4: ("A* Manhattan",        h_manhattan),
}


def imprimir_tabuleiro(puzzle):
    for i in range(3):
        linha = puzzle.estado[i*3:(i+1)*3]
        print(" ".join(str(t) if t != 0 else "_" for t in linha))


def main():
    if len(sys.argv) != 3:
        print("Uso: python3 main.py \"<9 numeros>\" <1-4>")
        print("  1=CustoUniforme  2=A*NaoAdmissivel  3=A*ForaDoLugar  4=A*Manhattan")
        sys.exit(1)

    tabuleiro = list(map(int, sys.argv[1].split()))
    num_alg = int(sys.argv[2])

    if len(tabuleiro) != 9 or num_alg not in HEURISTICAS:
        print("Entrada invalida.")
        sys.exit(1)

    inicio = Puzzle(tabuleiro)
    nome, heuristica = HEURISTICAS[num_alg]

    print(f"\nAlgoritmo : {nome}")
    print("Estado inicial:")
    imprimir_tabuleiro(inicio)

    resultado = a_estrela(inicio, heuristica)

    if resultado is None:
        print("\nEstado insoluvel.")
        sys.exit(0)

    print(f"\nCaminho ({resultado['tamanho_caminho']} movimentos):")
    imprimir_tabuleiro(inicio)
    for passo in resultado["caminho"]:
        print("  ->")
        imprimir_tabuleiro(passo)

    print(f"\nNos visitados     : {resultado['total_visitados']}")
    print(f"Tamanho do caminho: {resultado['tamanho_caminho']}")
    print(f"Tempo de execucao : {resultado['tempo_execucao']:.4f}s")
    print(f"Max fronteira     : {resultado['max_fronteira']}")

    salvar_resultado(resultado.get("fronteira", []), resultado.get("visitados", []), "resultado.json")
    print("\nResultado salvo em resultado.json")


if __name__ == "__main__":
    main()
