class Puzzle:
    OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    _MOVIMENTOS = [
        (-3, "CIMA",      None),
        (+3, "BAIXO",     None),
        (-1, "ESQUERDA",  lambda col: col != 0),
        (+1, "DIREITA",   lambda col: col != 2),
    ]

    def __init__(self, tabuleiro):
        self.estado = tuple(tabuleiro)

    def pos_vazio(self):
        return self.estado.index(0)

    def eh_objetivo(self):
        return self.estado == self.OBJETIVO

    def eh_soluvel(self):
        pecas = [x for x in self.estado if x != 0]
        inversoes = sum(
            1 for i in range(len(pecas))
            for j in range(i + 1, len(pecas))
            if pecas[i] > pecas[j]
        )
        return inversoes % 2 == 0

    def vizinhos(self):
        resultado = []
        vazio = self.pos_vazio()
        col = vazio % 3
        for delta, _, restricao in self._MOVIMENTOS:
            if restricao and not restricao(col):
                continue
            alvo = vazio + delta
            if not (0 <= alvo <= 8):
                continue
            lista = list(self.estado)
            lista[vazio], lista[alvo] = lista[alvo], lista[vazio]
            resultado.append(Puzzle(lista))
        return resultado

    def __eq__(self, outro):
        if not isinstance(outro, Puzzle):
            return NotImplemented
        return self.estado == outro.estado

    def __hash__(self):
        return hash(self.estado)

    def __repr__(self):
        linha = lambda i: self.estado[i*3:(i+1)*3]
        return "\n".join(str(list(linha(i))) for i in range(3))
