"""
Exporta a fronteira e os visitados ao término da busca.

Detecta o formato pelo sufixo do caminho_arquivo:
  .json -> JSON
  qualquer outro -> TXT legível
"""

import json


def salvar_resultado(fronteira, visitados, caminho_arquivo):
    """
    fronteira       : lista de Puzzle (lista_abertos no término)
    visitados       : lista de Puzzle (fechados no término)
    caminho_arquivo : caminho do arquivo de saída (.json ou .txt)
    """
    if caminho_arquivo.endswith(".json"):
        _salvar_json(fronteira, visitados, caminho_arquivo)
    else:
        _salvar_txt(fronteira, visitados, caminho_arquivo)


def _salvar_json(fronteira, visitados, caminho_arquivo):
    dados = {
        "fronteira": [list(p.estado) for p in fronteira],
        "visitados": [list(p.estado) for p in visitados],
    }
    with open(caminho_arquivo, "w") as arquivo:
        json.dump(dados, arquivo, indent=2)


def _salvar_txt(fronteira, visitados, caminho_arquivo):
    def formatar(estados):
        if not estados:
            return "  (vazio)\n"
        linhas = ""
        for p in estados:
            linha = lambda i: p.estado[i*3:(i+1)*3]
            linhas += "\n".join(
                "  " + " ".join(str(t) if t != 0 else "_" for t in linha(i))
                for i in range(3)
            )
            linhas += "\n---\n"
        return linhas

    with open(caminho_arquivo, "w") as arquivo:
        arquivo.write("=== FRONTEIRA ===\n")
        arquivo.write(formatar(fronteira))
        arquivo.write("\n=== VISITADOS ===\n")
        arquivo.write(formatar(visitados))
