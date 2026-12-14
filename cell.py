class Cell:
    def __init__(self, row: int, col: int, value: int = 0, is_fixed: bool = False):
        self.row = row
        self.col = col
        self.value = value
        self.is_fixed = is_fixed

    def is_empty(self) -> bool:
        return self.value == 0

    def clear(self) -> bool:
        if self.is_fixed:
            return False
        self.value = 0
        return True

    def __repr__(self) -> str:
        return f"Cell({self.row}, {self.col}, val={self.value}, fixed={self.is_fixed})"