"""
Exporta a fronteira e os visitados ao término da busca.

Detecta o formato pelo sufixo do filepath:
  .json -> JSON
  qualquer outro -> TXT legível
"""

import json


def save_results(frontier, visited, filepath):
    """
    frontier : lista de Puzzle (open_list no término)
    visited  : lista de Puzzle (closed_set no término)
    filepath : caminho do arquivo de saída (.json ou .txt)
    """
    if filepath.endswith(".json"):
        _save_json(frontier, visited, filepath)
    else:
        _save_txt(frontier, visited, filepath)


def _save_json(frontier, visited, filepath):
    data = {
        "frontier": [list(p.state) for p in frontier],
        "visited":  [list(p.state) for p in visited],
    }
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def _save_txt(frontier, visited, filepath):
    def fmt(puzzles):
        if not puzzles:
            return "  (vazio)\n"
        lines = ""
        for p in puzzles:
            row = lambda i: p.state[i*3:(i+1)*3]
            lines += "\n".join(
                "  " + " ".join(str(t) if t != 0 else "_" for t in row(i))
                for i in range(3)
            )
            lines += "\n---\n"
        return lines

    with open(filepath, "w") as f:
        f.write("=== FRONTIER ===\n")
        f.write(fmt(frontier))
        f.write("\n=== VISITED ===\n")
        f.write(fmt(visited))
