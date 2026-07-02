from bishop import Bishop
from rook import Rook
from piece import Piece


class Queen(Piece):
    @property
    def symbol(self):
        return 'Q' if self.is_white else 'q'

    def moves(self, board, row, col):
        return Rook.moves(self, board, row, col) + Bishop.moves(self, board, row, col)