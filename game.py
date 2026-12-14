import random
import time
from board import Board
from generator import Generator
from validator import Validator


class Game:
    def __init__(self, difficulty: str = "Easy"):
        self.difficulty = difficulty
        self.board = Board()
        self.solution = Board()
        self.moves = 0
        self.mistakes = 0
        self.start_time = time.time()
        self.finished = False
        self.new_game(difficulty)
        self.solved_by_user = set()

    def new_game(self, difficulty: str | None = None) -> None:
        if difficulty:
            self.difficulty = difficulty
        self.board, self.solution = Generator.generate(self.difficulty)
        self.moves = 0
        self.mistakes = 0
        self.start_time = time.time()
        self.finished = False
        self.solved_by_user = set()

    def make_move(self, row: int, col: int, value: int) -> bool:
        if self.finished:
            return False
        success = self.board.set_value(row, col, value)
        if success:
            self.moves += 1
            if value != 0:
                if value == self.solution.get_value(row, col):
                    # Lock the cell once the correct answer is entered
                    self.board.set_fixed(row, col, True)
                    self.solved_by_user.add((row, col))
                else:
                    self.mistakes += 1
            if self.is_won():
                self.finished = True
        return success

    def get_conflicts(self) -> set[tuple[int, int]]:
        return Validator.get_conflicts(self.board)

    def check_board(self) -> set[tuple[int, int]]:
        wrong_cells = set()
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                cell = self.board.get_cell(r, c)
                if not cell.is_fixed and cell.value != 0:
                    if cell.value != self.solution.get_value(r, c):
                        wrong_cells.add((r, c))
        return wrong_cells

    def give_hint(self) -> tuple[int, int, int] | None:
        if self.finished:
            return None

        candidates = []
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                cell = self.board.get_cell(r, c)
                if not cell.is_fixed and cell.value != self.solution.get_value(r, c):
                    candidates.append((r, c))

        if not candidates:
            return None

        row, col = random.choice(candidates)
        correct_val = self.solution.get_value(row, col)
        self.board.set_value(row, col, correct_val, force=True)
        self.board.set_fixed(row, col, True)
        self.solved_by_user.add((row, col))
        self.moves += 1

        if self.is_won():
            self.finished = True
        return (row, col, correct_val)

    def auto_solve(self) -> None:
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                if not self.board.get_cell(r, c).is_fixed:
                    self.solved_by_user.add((r, c))
                val = self.solution.get_value(r, c)
                self.board.set_value(r, c, val, force=True)
                self.board.set_fixed(r, c, True)
        self.finished = True

    def is_won(self) -> bool:
        return Validator.is_complete(self.board)

    def get_elapsed_seconds(self) -> int:
        return int(time.time() - self.start_time)