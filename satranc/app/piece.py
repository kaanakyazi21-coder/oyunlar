class Piece:
    """
    Base class for all chess pieces.
    """

    def __init__(self, is_white):
        self.is_white = is_white

    @property
    def symbol(self):
        """
        Return the symbol for this piece.
        """
        raise NotImplemented

    def moves(self, board, row, col):
        """
        Return a list of valid moves for this piece.
        :param board: The chess board.
        :param row: The row of the piece.
        :param col: The column of the piece.
        :return: A list of tuples representing valid moves.
        """
        return []

    def is_enemy(self,other):
        """
        Check if the other piece is an enemy.
        :param other: The other piece.
        :return: True if the other piece is an enemy, False otherwise.
        """
        return other is not None and self.is_white != other.is_white