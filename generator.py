import random
from board import Board
from solver import Solver


class Generator:
    DIFFICULTIES = {
        "Easy": 35,
        "Medium": 45,
        "Hard": 53,
    }

    @staticmethod
    def generate(difficulty: str = "Easy") -> tuple[Board, Board]:
        target_blanks = Generator.DIFFICULTIES.get(difficulty, 35)

        # 1. Generate a full valid solved board
        solution = Board()
        Solver.solve(solution, randomize=True)

        # 2. Clone it to start removing cells
        puzzle = solution.clone()
        positions = [(r, c) for r in range(Board.SIZE) for c in range(Board.SIZE)]
        random.shuffle(positions)

        removed = 0
        for row, col in positions:
            if removed >= target_blanks:
                break

            backup = puzzle.get_value(row, col)
            puzzle.set_value(row, col, 0, force=True)

            # 3. Verify unique solution
            if Solver.count_solutions(puzzle, limit=2) == 1:
                removed += 1
            else:
                puzzle.set_value(row, col, backup, force=True)

        # 4. Lock all remaining given cells
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                puzzle.set_fixed(r, c, puzzle.get_value(r, c) != 0)

        return puzzle, solution


if __name__ == "__main__":
    puzzle, solution = Generator.generate("Medium")
    print("the puzzle level is(Medium):")
    puzzle.display()
    print("solutions counted:", Solver.count_solutions(puzzle))