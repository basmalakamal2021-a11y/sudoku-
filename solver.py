import random
from board import Board
from validator import Validator


class Solver:
    @staticmethod
    def find_empty(board: Board) -> tuple[int, int] | None:
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                if board.get_value(r, c) == 0:
                    return (r, c)
        return None

    @staticmethod
    def solve(board: Board, randomize: bool = False) -> bool:
        empty = Solver.find_empty(board)
        if not empty:
            return True  # No empty cells left -> solved!

        row, col = empty
        numbers = list(range(1, 10))
        if randomize:
            random.shuffle(numbers)

        for num in numbers:
            if Validator.is_valid_move(board, row, col, num):
                board.set_value(row, col, num, force=True)
                if Solver.solve(board, randomize=randomize):
                    return True
                board.set_value(row, col, 0, force=True)  # Backtrack

        return False

    @staticmethod
    def count_solutions(board: Board, limit: int = 2) -> int:
        working = board.clone()
        return Solver._count_helper(working, limit)

    @staticmethod
    def _count_helper(board: Board, limit: int) -> int:
        empty = Solver.find_empty(board)
        if not empty:
            return 1

        row, col = empty
        total = 0

        for num in range(1, 10):
            if Validator.is_valid_move(board, row, col, num):
                board.set_value(row, col, num, force=True)
                total += Solver._count_helper(board, limit - total)
                board.set_value(row, col, 0, force=True)  # Backtrack

                if total >= limit:
                    return total

        return total


if __name__ == "__main__":
    b = Board()
    Solver.solve(b, randomize=True)
    print("all solved🤩🤩congrats:")
    b.display()
    print("solutions counted:", Solver.count_solutions(b))