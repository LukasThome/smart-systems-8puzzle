# Trabalho Prático 1 — Métodos de Busca (8-puzzle)

**Disciplina:** Sistemas Inteligentes — UFSC  
**Professora:** Nathalia da Cruz Alves  
**Prazo:** 30/04/2026

Implementação do algoritmo A* aplicado ao 8-puzzle, com 4 variações de heurística.

---

## Estrutura do projeto

```
pratico_01/
├── puzzle.py        # Classe Puzzle — estado, movimentos, verificações
├── heuristics.py    # 4 funções heurísticas
├── search.py        # Motor de busca A* genérico
├── output.py        # Exportação de resultados (.json / .txt)
├── main.py          # Entry point — leitura de entrada e exibição
└── tests/
    ├── test_puzzle.py
    ├── test_heuristics.py
    ├── test_search.py
    └── test_output.py
```

---

## Como executar

```bash
python3 main.py "<estado_inicial>" <algoritmo>
```

- `estado_inicial`: 9 números separados por espaço, onde `0` é o espaço vazio
- `algoritmo`: número de 1 a 4

**Exemplos:**

```bash
# Fácil (2 movimentos) com A* Manhattan
python3 main.py "1 2 3 4 5 6 0 7 8" 4

# Médio com A* Misplaced
python3 main.py "1 2 3 4 0 5 6 7 8" 3

# Difícil com Custo Uniforme
python3 main.py "8 7 6 5 4 3 2 1 0" 1
```

---

## Algoritmos disponíveis

| # | Nome | Heurística | Admissível |
|---|------|-----------|------------|
| 1 | Custo Uniforme | `h(n) = 0` (equivale a Dijkstra) | — |
| 2 | A* Não Admissível | Peças fora do lugar × 3 | Não |
| 3 | A* Misplaced | Peças fora do lugar | Sim |
| 4 | A* Manhattan | Soma das distâncias de Manhattan | Sim |

### Estado goal

```
1  2  3
4  5  6
7  8  _
```

---

## Saída do programa

```
Algoritmo : A* Manhattan
Estado inicial:
1  2  3
4  5  6
_  7  8

Caminho (2 movimentos):
...

Nós visitados     : 3
Tamanho do caminho: 2
Tempo de execução : 0.0001s
Máx. fronteira    : 3

Resultado salvo em resultado.json
```

Além da saída no terminal, um arquivo `resultado.json` (ou `.txt`) é gerado com a fronteira e os nós visitados no momento do término.

---

## Testes

```bash
# Instalar pytest (primeira vez)
pip3 install pytest

# Rodar todos os testes
python3 -m pytest tests/ -v

# Rodar testes de um módulo específico
python3 -m pytest tests/test_heuristics.py -v
```

### Cobertura dos testes

| Arquivo de teste | O que verifica |
|---|---|
| `test_puzzle.py` | `blank_pos`, `is_goal`, `is_solvable`, `get_neighbors`, `__eq__`, `__hash__` |
| `test_heuristics.py` | Valor correto de cada heurística, admissibilidade, dominância Manhattan ≥ Misplaced |
| `test_search.py` | Validade do caminho, otimalidade, estatísticas, estado insolúvel |
| `test_output.py` | Criação de arquivo, estrutura JSON, conteúdo TXT |

---

## Heurísticas — comparação teórica

**Admissibilidade:** `h(n) ≤ custo_real(n)` — garante que A* encontra o caminho ótimo.

**Dominância:** se `h1(n) ≥ h2(n)` para todo n, h1 domina h2 e expande menos nós.

```
Precisão crescente:  h_zero  <  h_misplaced  ≤  h_manhattan
Nós expandidos:      muito   >    menos       >   mínimo
```

`h_non_admissible` pode encontrar soluções **sub-ótimas**, mas geralmente é mais rápida em estados difíceis por superestimar e guiar a busca agressivamente.

---

## Referências

- Russell, S.; Norvig, P. *Artificial Intelligence: A Modern Approach*. Cap. 3.
- Luger, G. *Artificial Intelligence: Structures and Strategies*. Cap. 4.
