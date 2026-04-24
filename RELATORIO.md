# Relatório — Trabalho Prático 1: Métodos de Busca (8-puzzle)

**Disciplina:** Sistemas Inteligentes — UFSC  
**Professora:** Nathalia da Cruz Alves

---

## 1. Visão geral da solução

O programa resolve o 8-puzzle usando o algoritmo **A\***. A entrada é um tabuleiro 3×3 desordenado; a saída é a **sequência mínima de movimentos** para atingir o estado final:

```
1  2  3
4  5  6
7  8  _
```

Foram implementadas **4 variações**, diferindo apenas na função heurística `h(n)`:

| # | Variação | Heurística |
|---|----------|-----------|
| 1 | Custo Uniforme | `h(n) = 0` |
| 2 | A* Não Admissível | peças fora do lugar × 3 |
| 3 | A* Misplaced | peças fora do lugar |
| 4 | A* Manhattan | soma das distâncias de Manhattan |

---

## 2. Módulos principais e suas relações com o A*

### `puzzle.py` — Representação do estado

A classe `Puzzle` encapsula o estado do tabuleiro como uma **tupla imutável de 9 inteiros** (índices 0–8), onde `0` representa o espaço vazio.

```
índices do tabuleiro:
  0  1  2
  3  4  5
  6  7  8
```

**Métodos relevantes:**

| Método | Papel no A* |
|--------|------------|
| `pos_vazio()` | localiza o espaço vazio para gerar movimentos |
| `eh_objetivo()` | condição de parada do A* |
| `eh_soluvel()` | evita rodar a busca em estados impossíveis |
| `vizinhos()` | **expande um nó** — gera os estados filhos |
| `__eq__` / `__hash__` | permite usar `Puzzle` em `set` (fechados) e como chave de dict |

**`vizinhos()` — como funciona:**

Para cada um dos 4 movimentos possíveis (UP, DOWN, LEFT, RIGHT), o método verifica se o movimento é válido (não sai das bordas) e retorna um novo `Puzzle` com as posições do espaço vazio e da peça adjacente trocadas.

```python
# Regras de validade por movimento:
UP    → blank - 3  (válido se blank >= 3, ou seja, não está na linha 0)
DOWN  → blank + 3  (válido se blank <= 5, ou seja, não está na linha 2)
LEFT  → blank - 1  (válido se blank % 3 != 0, ou seja, não está na coluna 0)
RIGHT → blank + 1  (válido se blank % 3 != 2, ou seja, não está na coluna 2)
```

**`eh_soluvel()` — paridade das inversões:**

Uma **inversão** ocorre quando uma peça de valor maior aparece antes de uma peça de valor menor na leitura linear do tabuleiro. Se o número de inversões for par, o estado é solúvel; se for ímpar, é insolúvel. O espaço vazio não é contado.

---

### `heuristics.py` — Funções heurísticas

Cada função recebe um `Puzzle` e retorna um inteiro estimando quantos movimentos ainda faltam para o goal.

#### `h_zero` — Custo Uniforme
```python
return 0
```
Sem heurística. O A* vira Dijkstra: explora em camadas de custo crescente. Garante solução ótima, mas expande muitos nós desnecessariamente.

---

#### `h_fora_do_lugar` — Peças Fora do Lugar
```python
sum(1 for i, tile in enumerate(puzzle.state)
    if tile != 0 and tile != GOAL[i])
```
Conta quantas peças não estão na posição correta (ignora o espaço vazio).

**É admissível** porque cada peça fora do lugar precisa de **ao menos 1 movimento** para chegar ao destino — nunca superestima.

---

#### `h_manhattan` — Distância de Manhattan
```python
sum(|linha_atual - linha_goal| + |coluna_atual - coluna_goal|
    for cada peça ≠ 0)
```
Para cada peça, calcula a distância entre sua posição atual e sua posição no estado goal, contando apenas movimentos horizontais e verticais (sem diagonais).

**É admissível** porque cada movimento desloca uma peça exatamente 1 casa — a distância de Manhattan é o mínimo de movimentos que aquela peça precisaria se estivesse sozinha no tabuleiro.

**Domina `h_fora_do_lugar`**: `h_manhattan(n) ≥ h_fora_do_lugar(n)` sempre — é mais precisa e expande menos nós.

**Exemplo de cálculo:**

```
Estado: (0,1,2,3,4,5,6,7,8)    Goal: (1,2,3,4,5,6,7,8,0)

tile 1: posição atual (0,1) → goal (0,0) → distância = 1
tile 2: posição atual (0,2) → goal (0,1) → distância = 1
tile 3: posição atual (1,0) → goal (0,2) → distância = 1+2 = 3
tile 4: posição atual (1,1) → goal (1,0) → distância = 1
tile 5: posição atual (1,2) → goal (1,1) → distância = 1
tile 6: posição atual (2,0) → goal (1,2) → distância = 1+2 = 3
tile 7: posição atual (2,1) → goal (2,0) → distância = 1
tile 8: posição atual (2,2) → goal (2,1) → distância = 1
                                             Total = 12
```

---

#### `h_nao_admissivel` — Não Admissível
```python
return h_fora_do_lugar(puzzle) * 3
```
Multiplica `h_fora_do_lugar` por 3, **superestimando** o custo real. Em muitos casos o custo real é menor que este valor, violando a admissibilidade. Isso pode levar o A* a retornar soluções sub-ótimas, mas a busca tende a ser mais rápida em estados difíceis porque guia o algoritmo agressivamente em direção ao goal.

---

### `search.py` — Motor de Busca A*

#### Estruturas de dados

| Estrutura | Tipo Python | Papel |
|-----------|------------|-------|
| `lista_abertos` | `heapq` (min-heap) | Fronteira: estados a explorar, ordenados por `f = g + h` |
| `fechados` | `set` de `Puzzle` | Estados já expandidos — evita reprocessar |

#### Fluxo do algoritmo

```
1. Verificar is_solvable() → se não, retornar None imediatamente

2. Inserir estado inicial na lista_abertos com f = h(start), g = 0

3. Repetir:
   a. Extrair o nó com menor f da lista_abertos
   b. Se já está no fechados → ignorar (chegou por caminho mais longo)
   c. Adicionar ao fechados
   d. Se é o goal → retornar caminho e estatísticas
   e. Para cada vizinho não visitado:
        - Calcular g_novo = g_atual + 1
        - Calcular f_novo = g_novo + h(vizinho)
        - Inserir na lista_abertos com o caminho acumulado

4. Se lista_abertos esvaziar → sem solução (não deve ocorrer se is_solvable() = True)
```

#### Gerenciamento da fronteira — verificações antes de inserir

Antes de inserir um estado na `lista_abertos`, o algoritmo verifica:

1. **`if neighbor in fechados`** — se o vizinho já foi expandido, não faz sentido inseri-lo novamente (já encontramos o caminho ótimo até ele).

2. **`if current in fechados` (após extrair)** — o heap pode conter entradas duplicadas de um mesmo estado com custos diferentes. Ao extrair, descartamos se já foi processado. Isso substitui a atualização de custo no heap (que o `heapq` do Python não suporta nativamente) de forma simples e correta.

#### Por que usar `heapq`?

O A* precisa sempre expandir o nó com **menor `f`**. O `heapq` mantém essa propriedade em O(log n) por inserção/extração, tornando a busca eficiente.

#### `tie_breaker`

Quando dois nós têm o mesmo `f`, o heap precisa de um critério de desempate. Usamos um contador incremental para evitar comparar objetos `Puzzle` diretamente (o que causaria erro pois `Puzzle` não define `<`).

---

### `output.py` — Exportação de Resultados

Salva a fronteira (`lista_abertos` no término) e os visitados (`fechados`) em arquivo. Detecta o formato pelo sufixo:

- `.json` → lista de estados como arrays de 9 inteiros
- qualquer outro → texto legível com o tabuleiro desenhado

---

### `main.py` — Orquestração

Lê os argumentos da linha de comando, instancia o `Puzzle` inicial, seleciona a heurística e chama `astar()`. Exibe o caminho passo a passo e as estatísticas, e salva o arquivo de resultado.

---

## 3. Descrição das heurísticas e comparação

### Admissibilidade

Uma heurística é **admissível** se nunca superestima o custo real. O A* com heurística admissível **sempre encontra a solução ótima**.

| Heurística | Admissível | Razão |
|------------|-----------|-------|
| `h_zero` | — (trivialmente) | sempre 0 ≤ custo real |
| `h_fora_do_lugar` | Sim | cada peça fora do lugar precisa de ≥ 1 movimento |
| `h_manhattan` | Sim | distância mínima sem considerar bloqueios |
| `h_nao_admissivel` | **Não** | misplaced × 3 pode superar o custo real |

### Dominância

`h_manhattan` domina `h_fora_do_lugar`: `h_manhattan(n) ≥ h_fora_do_lugar(n)` para todo estado `n`. Isso significa que Manhattan é mais informada e o A* com ela expande **menos nós**.

### Comparação de desempenho

#### Caso fácil — 2 movimentos: `(1,2,3,4,5,6,0,7,8)`

| Algoritmo | Nós visitados | Tamanho do caminho |
|-----------|-------------|-------------------|
| Custo Uniforme | ~3 | 2 |
| A* Não Admissível | ~3 | 2 (pode variar) |
| A* Misplaced | ~3 | 2 |
| A* Manhattan | ~3 | 2 |

#### Caso médio — ~10 movimentos: `(1,2,3,4,0,5,6,7,8)`

| Algoritmo | Nós visitados | Tamanho do caminho |
|-----------|-------------|-------------------|
| Custo Uniforme | muito mais | ótimo |
| A* Não Admissível | poucos | pode ser sub-ótimo |
| A* Misplaced | moderado | ótimo |
| A* Manhattan | mínimo | ótimo |

#### Caso difícil — ~26 movimentos: `(8,7,6,5,4,3,2,1,0)`

| Algoritmo | Nós visitados | Tamanho do caminho |
|-----------|-------------|-------------------|
| Custo Uniforme | muito alto | ótimo |
| A* Não Admissível | baixo | pode ser sub-ótimo |
| A* Misplaced | médio | ótimo |
| A* Manhattan | menor | ótimo |

**Conclusão:** A* Manhattan é a melhor variação admissível. A* Não Admissível é mais rápida em casos difíceis, mas pode não encontrar o caminho mínimo.

---

## 4. Referências

- Russell, S.; Norvig, P. *Artificial Intelligence: A Modern Approach*, Cap. 3 — Search.
- Luger, G. *Artificial Intelligence: Structures and Strategies*, Cap. 4 — Heuristic Search.
- Auxiliar de pesquisa: Claude (Anthropic) — apoio na estruturação e revisão do código.
