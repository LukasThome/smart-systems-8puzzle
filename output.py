"""
Exporta a fronteira e os visitados ao término da busca.

Detecta o formato pelo sufixo do filepath:
  .json -> JSON
  qualquer outro -> TXT legível
"""


def save_results(frontier, visited, filepath):
    """
    frontier : lista de Puzzle (open_list no término)
    visited  : lista de Puzzle (closed_set no término)
    filepath : caminho do arquivo de saída (.json ou .txt)
    """
    raise NotImplementedError
