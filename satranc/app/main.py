import sys
from board import Board

sys.stdout.reconfigure(encoding="utf-8")

FILES = "abcdefgh"


def square_to_coords(square: str):
    """Convert algebraic notation (e.g. 'e2') to (row, col)."""
    file_char, rank_char = square[0].lower(), square[1]
    col = FILES.index(file_char)
    row = 8 - int(rank_char)
    return row, col


def coords_to_square(row, col):
    return f"{FILES[col]}{8 - row}"


def print_board(board: Board):
    print()
    for row in range(8):
        rank = 8 - row
        cells = []
        for col in range(8):
            piece = board.get_piece(row, col)
            cells.append(piece.symbol if piece else ".")
        print(f"{rank}  " + " ".join(cells))
    print("   " + " ".join(FILES.upper()))
    print()


def parse_move(text: str):
    parts = text.strip().lower().split()
    if len(parts) != 2:
        return None
    try:
        return square_to_coords(parts[0]), square_to_coords(parts[1])
    except (ValueError, IndexError):
        return None


def main():
    board = Board()
    white_to_move = True

    while True:
        print_board(board)
        player = "Beyaz" if white_to_move else "Siyah"
        move_text = input(f"{player} hamlesi (örn: e2 e4, çıkmak için q): ")

        if move_text.strip().lower() == "q":
            print("Oyun sonlandırıldı.")
            break

        move = parse_move(move_text)
        if move is None:
            print("Geçersiz format. Örnek: e2 e4")
            continue

        (from_row, from_col), (to_row, to_col) = move
        piece = board.get_piece(from_row, from_col)

        if piece is None:
            print("O karede taş yok.")
            continue
        if piece.is_white != white_to_move:
            print("Sıra sende değil.")
            continue

        legal_moves = piece.moves(board, from_row, from_col)
        if (to_row, to_col) not in legal_moves:
            print("Geçersiz hamle.")
            continue

        target = board.get_piece(to_row, to_col)
        board.grid[to_row][to_col] = piece
        board.grid[from_row][from_col] = None

        if target is not None and target.symbol.lower() == "k":
            print_board(board)
            print(f"{player} kazandı! ({target.symbol} yakalandı)")
            break

        white_to_move = not white_to_move


if __name__ == "__main__":
    main()
