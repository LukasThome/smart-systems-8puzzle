# Tabela Comparativa — Desempenho das 4 Variações

Estado objetivo: `1 2 3 / 4 5 6 / 7 8 _`

**Legenda**
- Caminho: número de movimentos da solução encontrada
- Nós visit.: total de estados expandidos
- Máx front.: maior tamanho da lista de abertos durante a busca
- Tempo: em segundos
- **(sub)**: solução sub-ótima (não admissível pode superar o custo mínimo)

---

## Caso Fácil — 2 movimentos
Estado inicial: `1 2 3 / 4 5 6 / _ 7 8`

| Algoritmo          | Caminho | Nós visit. | Máx front. | Tempo (s) |
|--------------------|--------:|-----------:|-----------:|----------:|
| Custo Uniforme     |       2 |          7 |          8 |    0.0001 |
| A* Não Admissível  |       2 |          3 |          3 |    0.0000 |
| A* Fora do Lugar   |       2 |          3 |          3 |    0.0000 |
| A* Manhattan       |       2 |          3 |          3 |    0.0000 |

---

## Caso Médio 1 — 14 movimentos
Estado inicial: `1 2 5 / 4 3 8 / _ 7 6`

| Algoritmo          | Caminho | Nós visit. | Máx front. | Tempo (s) |
|--------------------|--------:|-----------:|-----------:|----------:|
| Custo Uniforme     |      14 |      3.056 |      2.047 |    0.0217 |
| A* Não Admissível  |  **18** **(sub)** |        295 |        204 |    0.0024 |
| A* Fora do Lugar   |      14 |        254 |        179 |    0.0019 |
| A* Manhattan       |      14 |     **99** |     **65** |    0.0008 |

---

## Caso Médio 2 — 12 movimentos
Estado inicial: `4 3 6 / 7 1 8 / 5 2 _`

| Algoritmo          | Caminho | Nós visit. | Máx front. | Tempo (s) |
|--------------------|--------:|-----------:|-----------:|----------:|
| Custo Uniforme     |      12 |      1.104 |        770 |    0.0064 |
| A* Não Admissível  |      12 |     **25** |     **19** |    0.0002 |
| A* Fora do Lugar   |      12 |         70 |         52 |    0.0005 |
| A* Manhattan       |      12 |         14 |         12 |    0.0001 |

---

## Caso Difícil 1 — 21 movimentos
Estado inicial: `3 1 2 / _ 4 5 / 6 7 8`

| Algoritmo          | Caminho | Nós visit. | Máx front. | Tempo (s) |
|--------------------|--------:|-----------:|-----------:|----------:|
| Custo Uniforme     |      21 |     77.221 |     26.813 |    0.7540 |
| A* Não Admissível  |  **23** **(sub)** |      3.005 |      1.978 |    0.0867 |
| A* Fora do Lugar   |      21 |      5.979 |      3.563 |    0.0601 |
| A* Manhattan       |      21 |    **997** |    **593** |    0.0101 |

---

## Caso Difícil 2 — 30 movimentos
Estado inicial: `8 7 6 / 5 4 3 / 2 1 _`

| Algoritmo          | Caminho | Nós visit. | Máx front. | Tempo (s) |
|--------------------|--------:|-----------:|-----------:|----------:|
| Custo Uniforme     |      30 |    181.393 |     32.763 |    1.8541 |
| A* Não Admissível  |      30 |     35.839 |     17.982 |    0.6386 |
| A* Fora do Lugar   |      30 |    115.484 |     30.620 |    1.5616 |
| A* Manhattan       |      30 |     18.441 |      8.419 |    0.2894 |

---

## Análise geral

| Heurística        | Admissível | Ótima | Nós (tendência)      |
|-------------------|:----------:|:-----:|----------------------|
| Custo Uniforme    | —          | Sim   | Muito alto           |
| A* Não Admissível | Não        | Não   | Baixo (mas sub-ótima)|
| A* Fora do Lugar  | Sim        | Sim   | Médio                |
| A* Manhattan      | Sim        | Sim   | Mínimo entre admissíveis |

**Conclusão:** A* Manhattan é a melhor variação admissível — encontra a solução ótima
expandindo significativamente menos nós que as demais. No caso difícil-1, visita 997 nós
contra 77.221 do Custo Uniforme (77x menos). A* Não Admissível é mais rápida em alguns
casos, mas abre mão da garantia de otimalidade.
