class Puzzle:
    GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    # Movimentos possíveis: (delta_index, nome, restrição de coluna)
    # UP=-3, DOWN=+3, LEFT=-1 (col!=0), RIGHT=+1 (col!=2)
    _MOVES = [
        (-3, "UP",    None),
        (+3, "DOWN",  None),
        (-1, "LEFT",  lambda col: col != 0),
        (+1, "RIGHT", lambda col: col != 2),
    ]

    def __init__(self, board):
        self.state = tuple(board)

    def blank_pos(self):
        return self.state.index(0)

    def is_goal(self):
        return self.state == self.GOAL_STATE

    def is_solvable(self):
        tiles = [x for x in self.state if x != 0]
        inv = sum(
            1 for i in range(len(tiles))
            for j in range(i + 1, len(tiles))
            if tiles[i] > tiles[j]
        )
        return inv % 2 == 0

    def get_neighbors(self):
        neighbors = []
        blank = self.blank_pos()
        col = blank % 3
        for delta, _, constraint in self._MOVES:
            if constraint and not constraint(col):
                continue
            target = blank + delta
            if not (0 <= target <= 8):
                continue
            lst = list(self.state)
            lst[blank], lst[target] = lst[target], lst[blank]
            neighbors.append(Puzzle(lst))
        return neighbors

    def __eq__(self, other):
        if not isinstance(other, Puzzle):
            return NotImplemented
        return self.state == other.state

    def __hash__(self):
        return hash(self.state)

    def __repr__(self):
        row = lambda i: self.state[i*3:(i+1)*3]
        return "\n".join(str(list(row(i))) for i in range(3))
