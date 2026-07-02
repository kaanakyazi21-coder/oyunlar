from piece import Piece


class King(Piece):
    @property
    def symbol(self):
        return 'K' if self.is_white else 'k'

    def moves(self, board, row, col):
        possible_moves = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue

                nr, nc = row + dr, col + dc
                if board.is_inside(nr, nc) and (board.is_empty(nr, nc) or self.is_enemy(board.get_piece(nr, nc))):
                    possible_moves.append((nr, nc))
        return possible_moves