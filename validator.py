from board import Board


class Validator:
    @staticmethod
    def is_valid_move(board: Board, row: int, col: int, num: int) -> bool:
        if not (1 <= num <= 9):
            return False

        # Check row
        for c in range(Board.SIZE):
            if c != col and board.get_value(row, c) == num:
                return False

        # Check column
        for r in range(Board.SIZE):
            if r != row and board.get_value(r, col) == num:
                return False

        # Check 3x3 box
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if (r != row or c != col) and board.get_value(r, c) == num:
                    return False

        return True

    @staticmethod
    def get_conflicts(board: Board) -> set[tuple[int, int]]:
        conflicts = set()
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                val = board.get_value(r, c)
                if val != 0 and not Validator.is_valid_move(board, r, c, val):
                    conflicts.add((r, c))
        return conflicts

    @staticmethod
    def is_complete(board: Board) -> bool:
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                if board.get_value(r, c) == 0:
                    return False
        return len(Validator.get_conflicts(board)) == 0


if __name__ == "__main__":
    b = Board()
    b.set_value(0, 0, 5)
    print("can we put 5 in(0, 1)؟", Validator.is_valid_move(b, 0, 1, 5))  # False
    print(" can we put 3 in(0, 1)؟", Validator.is_valid_move(b, 0, 1, 3))  # True