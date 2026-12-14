from cell import Cell


class Board:
    SIZE = 9

    def __init__(self):
        self.__grid = [
            [Cell(r, c) for c in range(self.SIZE)]
            for r in range(self.SIZE)
        ]

    def get_cell(self, row: int, col: int) -> Cell:
        return self.__grid[row][col]

    def get_value(self, row: int, col: int) -> int:
        return self.__grid[row][col].value

    def set_value(self, row: int, col: int, value: int, force: bool = False) -> bool:
        if not (0 <= value <= 9):
            return False
        cell = self.__grid[row][col]
        if cell.is_fixed and not force:
            return False
        cell.value = value
        return True

    def set_fixed(self, row: int, col: int, is_fixed: bool) -> None:
        self.__grid[row][col].is_fixed = is_fixed

    def clone(self) -> "Board":
        new_board = Board()
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                src = self.__grid[r][c]
                new_board.set_value(r, c, src.value, force=True)
                new_board.set_fixed(r, c, src.is_fixed)
        return new_board

    def load_from_matrix(self, matrix: list[list[int]]) -> None:
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                val = matrix[r][c]
                self.set_value(r, c, val, force=True)
                self.set_fixed(r, c, val != 0)

    def to_matrix(self) -> list[list[int]]:
        return [[self.__grid[r][c].value for c in range(self.SIZE)] for r in range(self.SIZE)]

    def display(self) -> None:
        for r in range(self.SIZE):
            if r % 3 == 0 and r != 0:
                print("-" * 21)
            row_str = []
            for c in range(self.SIZE):
                if c % 3 == 0 and c != 0:
                    row_str.append("|")
                val = self.__grid[r][c].value
                row_str.append(str(val) if val != 0 else ".")
            print(" ".join(row_str))


if __name__ == "__main__":
    b = Board()
    b.set_value(0, 0, 5)
    b.display()