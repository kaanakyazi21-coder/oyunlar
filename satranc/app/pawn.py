from piece import Piece


# Kalıtım (Miras alma/Inheritance): Piyon classı, Piece sınıfından türetilmiştir. Piyon aslında bir Taştır demek isteriz. Bu sayede Piece sınıfının özellikleri Pawn sınıfı tarafında kullanılabilir.

class Pawn(Piece):
    @property
    def symbol(self):
        """
        Override the symbol property from the Piece class.
        Return the symbol for this piece.
        """
        return 'P' if self.is_white else 'p'

    def moves(self, board, row, col):
        """
        Override the moves method from the Piece class.
        Return a list of valid moves for this pawn.
        :param board: The chess board.
        :param row: The row of the piece.
        :param col: The column of the piece.
        :return: A list of tuples representing valid moves.
        """
        direction = -1 if self.is_white else 1
        possible_moves = []
        # Forward one square or if the pawn is on its starting row, it can move two squares forward.:
        if board.is_inside(row + direction, col):
            if board.is_empty(row + direction, col):
                possible_moves.append((row + direction, col))

        if board.is_inside(row + 2 * direction, col):
            if board.is_empty(row + direction, col):
                if board.is_empty(row + 2 * direction, col):
                    if row == 1 or row == 6:
                        possible_moves.append((row + 2 * direction, col))

        # Capture diagonally
        for col_direction in (-1, 1):
            target_row = row + direction
            target_col = col + col_direction
            if board.is_inside(target_row, target_col):
                target_piece = board.get_piece(target_row, target_col)
                if not board.is_empty(target_row, target_col) and self.is_enemy(target_piece):
                    possible_moves.append((target_row, target_col))

        return possible_moves