from pawn import Pawn
from bishop import Bishop
from king import King
from knight import Knight
from queen import Queen
from rook import Rook
from piece import Piece


class Board:
    def __init__(self):
        self.grid: list[list[Piece | None]] = [[None] * 8 for _ in range(8)]
        self.reset_board()

    def reset_board(self):
        # Siyahlar üstte
        self.grid[0] = [Rook(False), Knight(False), Bishop(False), Queen(False), King(False), Bishop(False),
                        Knight(False), Rook(False)]
        self.grid[1] = [Pawn(False) for _ in range(8)]

        # Beyazlar altta
        self.grid[6] = [Pawn(True) for _ in range(8)]
        self.grid[7] = [Rook(True), Knight(True), Bishop(True), Queen(True), King(True), Bishop(True),
                        Knight(True), Rook(True)]


    def is_empty(self, row, col):
        """
        Check if the square at (row, col) is empty.
        :param row: The row index.
        :param col: The column index.
        :return: True if the square is empty, False otherwise.
        """
        return self.grid[row][col] is None

    def get_piece(self, row, col):
        """
        Get the piece at (row, col).
        :param row: The row index.
        :param col: The column index.
        :return: The piece at the specified square or None if empty.
        """
        return self.grid[row][col]

    def is_inside(self, row, col):
        """
        Check if the (row, col) is inside the board.
        :param row: The row index.
        :param col: The column index.
        :return: True if inside the board, False otherwise.
        """
        return 0 <= row < 8 and 0 <= col < 8

# (0,0) (0,1) (0,2) (0,3) (0,4) (0,5) (0,6) (0,7)
# (1,0) (1,1) (1,2) (1,3) (1,4) (1,5) (1,6) (1,7)
# (2,0) (2,1) (2,2) (2,3) (2,4) (2,5) (2,6) (2,7)
# (3,0) (3,1) (3,2) (3,3) (3,4) (3,5) (3,6) (3,7)
# (4,0) (4,1) (4,2) (4,3) (4,4) (4,5) (4,6) (4,7)
# (5,0) (5,1) (5,2) (5,3) (5,4) (5,5) (5,6) (5,7)
# (6,0) (6,1) (6,2) (6,3) (6,4) (6,5) (6,6) (6,7)
# (7,0) (7,1) (7,2) (7,3) (7,4) (7,5) (7,6) (7,7)