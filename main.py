import tkinter as tk
from tkinter import font as tkfont, messagebox
from board import Board
from game import Game


class SudokuUI:
    # Brown & Mint Palette
    BG_CREAM = "#FFF2DF"
    BG_PEACH = "#FFE0B2"
    BG_MINT_CREAM = "#FBFADA"
    BG_SAGE = "#ADBC9F"
    CARAMEL = "#D3A376"
    TAUPE = "#8C6E63"
    ESPRESSO = "#3E2522"
    FOREST = "#12372A"
    SAGE_DARK = "#436850"

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Sudoku Game")
        self.root.resizable(False, False)
        self.root.configure(bg=self.BG_CREAM)

        available_fonts = tkfont.families()
        self.display_font = "Royal Avenue" if "Royal Avenue" in available_fonts else "Georgia"
        self.ui_font = "Georgia"

        self.game = Game("Easy")
        self.selected: tuple[int, int] | None = None
        self.wrong_cells: set[tuple[int, int]] = set()
        self.cell_buttons: list[list[tk.Label]] = [[None] * 9 for _ in range(9)]

        self._build_header()
        self._build_top_bar()
        self._build_grid()
        self._build_numpad()
        self._build_controls()

        self.root.bind("<Key>", self._on_key_press)
        self.refresh_board()
        self._update_timer()

    def _build_header(self) -> None:
        tk.Label(
            self.root,
            text="Sudoku",
            font=(self.display_font, 26, "bold"),
            bg=self.BG_CREAM,
            fg=self.ESPRESSO,
            pady=6,
        ).pack()

    def _build_top_bar(self) -> None:
        top = tk.Frame(self.root, bg=self.BG_CREAM, pady=6)
        top.pack(fill="x", padx=18)

        self.diff_var = tk.StringVar(value="Easy")
        diff_menu = tk.OptionMenu(top, self.diff_var, "Easy", "Medium", "Hard")
        diff_menu.config(
            font=(self.ui_font, 10, "bold"),
            bg=self.BG_MINT_CREAM,
            fg=self.FOREST,
            activebackground=self.BG_SAGE,
            relief="groove",
            width=7,
        )
        diff_menu.pack(side="left")

        self.moves_label = tk.Label(
            top, text="Moves: 0", font=(self.ui_font, 10, "bold"), bg=self.BG_CREAM, fg=self.ESPRESSO
        )
        self.moves_label.pack(side="left", padx=12)

        self.mistakes_label = tk.Label(
            top, text="Mistakes: 0", font=(self.ui_font, 10, "bold"), bg=self.BG_CREAM, fg=self.TAUPE
        )
        self.mistakes_label.pack(side="left", padx=8)

        self.timer_label = tk.Label(
            top, text="Time: 00:00", font=(self.ui_font, 10, "bold"), bg=self.BG_CREAM, fg=self.FOREST
        )
        self.timer_label.pack(side="right")

    def _build_grid(self) -> None:
        outer = tk.Frame(self.root, bg=self.ESPRESSO, padx=3, pady=3)
        outer.pack(padx=18, pady=6)

        for box_r in range(3):
            for box_c in range(3):
                box = tk.Frame(outer, bg=self.ESPRESSO, bd=1, relief="solid")
                box.grid(row=box_r, column=box_c, padx=1, pady=1)

                for i in range(3):
                    for j in range(3):
                        r = box_r * 3 + i
                        c = box_c * 3 + j
                        lbl = tk.Label(
                            box,
                            text="",
                            width=3,
                            height=1,
                            font=(self.display_font, 18, "bold"),
                            bg=self.BG_MINT_CREAM,
                            fg=self.FOREST,
                            bd=1,
                            relief="solid",
                        )
                        lbl.grid(row=i, column=j, padx=0, pady=0, ipadx=4, ipady=4)
                        lbl.bind("<Button-1>", lambda e, row=r, col=c: self._select_cell(row, col))
                        self.cell_buttons[r][c] = lbl

    def _build_numpad(self) -> None:
        pad = tk.Frame(self.root, bg=self.BG_CREAM, pady=8)
        pad.pack()

        for num in range(1, 10):
            btn = tk.Button(
                pad,
                text=str(num),
                width=3,
                font=(self.ui_font, 11, "bold"),
                bg=self.BG_MINT_CREAM,
                fg=self.FOREST,
                activebackground=self.BG_SAGE,
                relief="groove",
                command=lambda n=num: self._enter_number(n),
            )
            btn.pack(side="left", padx=2)

        erase_btn = tk.Button(
            pad,
            text="Erase",
            width=6,
            font=(self.ui_font, 10, "bold"),
            bg=self.BG_PEACH,
            fg=self.ESPRESSO,
            activebackground=self.CARAMEL,
            relief="groove",
            command=lambda: self._enter_number(0),
        )
        erase_btn.pack(side="left", padx=(6, 0))

    def _build_controls(self) -> None:
        ctrl = tk.Frame(self.root, bg=self.BG_CREAM, pady=8)
        ctrl.pack(pady=(0, 12))

        buttons = [
            ("New Game", self.FOREST, self.BG_MINT_CREAM, self._new_game),
            ("Hint", self.SAGE_DARK, self.BG_MINT_CREAM, self._hint),
            ("Check", self.CARAMEL, self.ESPRESSO, self._check),
            ("Auto-Solve", self.ESPRESSO, self.BG_CREAM, self._auto_solve),
        ]
        for text, bg_color, fg_color, cmd in buttons:
            tk.Button(
                ctrl,
                text=text,
                width=10,
                font=(self.ui_font, 10, "bold"),
                bg=bg_color,
                fg=fg_color,
                relief="flat",
                padx=4,
                pady=6,
                command=cmd,
            ).pack(side="left", padx=4)

    def _select_cell(self, row: int, col: int) -> None:
        self.selected = (row, col)
        self.refresh_board()

    def _on_key_press(self, event: tk.Event) -> None:
        if not self.selected:
            return
        r, c = self.selected

        if event.char in "123456789" and len(event.char) == 1:
            self._enter_number(int(event.char))
        elif event.keysym in ("BackSpace", "Delete", "0"):
            self._enter_number(0)
        elif event.keysym == "Up" and r > 0:
            self._select_cell(r - 1, c)
        elif event.keysym == "Down" and r < 8:
            self._select_cell(r + 1, c)
        elif event.keysym == "Left" and c > 0:
            self._select_cell(r, c - 1)
        elif event.keysym == "Right" and c < 8:
            self._select_cell(r, c + 1)

    def _enter_number(self, num: int) -> None:
        if not self.selected:
            return
        r, c = self.selected
        if self.game.make_move(r, c, num):
            self.wrong_cells.discard((r, c))
            self.refresh_board()
            if self.game.is_won():
                secs = self.game.get_elapsed_seconds()
                mins, s = divmod(secs, 60)
                messagebox.showinfo(
                    "Congratulations!",
                    f"You solved the {self.game.difficulty} puzzle!\n"
                    f"Time: {mins:02d}:{s:02d} | Moves: {self.game.moves} | Mistakes: {self.game.mistakes}",
                )

    def _new_game(self) -> None:
        self.game.new_game(self.diff_var.get())
        self.selected = None
        self.wrong_cells.clear()
        self.refresh_board()

    def _hint(self) -> None:
        hint = self.game.give_hint()
        if hint:
            r, c, _ = hint
            self.selected = (r, c)
            self.wrong_cells.discard((r, c))
            self.refresh_board()
            if self.game.is_won():
                messagebox.showinfo("Congratulations!", "Puzzle completed!")

    def _check(self) -> None:
        self.wrong_cells = self.game.check_board()
        self.refresh_board()
        if not self.wrong_cells:
            messagebox.showinfo("Check", "Everything you entered so far is correct!")
        else:
            messagebox.showwarning("Check", f"Found {len(self.wrong_cells)} incorrect cell(s).")

    def _auto_solve(self) -> None:
        self.game.auto_solve()
        self.wrong_cells.clear()
        self.refresh_board()

    def refresh_board(self) -> None:
        conflicts = self.game.get_conflicts()
        self.moves_label.config(text=f"Moves: {self.game.moves}")
        self.mistakes_label.config(text=f"Mistakes: {self.game.mistakes}")

        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                cell = self.game.board.get_cell(r, c)
                lbl = self.cell_buttons[r][c]
                lbl.config(text=str(cell.value) if cell.value != 0 else "")

                if (r, c) in conflicts or (r, c) in self.wrong_cells:
                    bg, fg = self.TAUPE, self.BG_CREAM
                elif self.selected == (r, c):
                    bg, fg = self.CARAMEL, self.ESPRESSO
                elif (r, c) in self.game.solved_by_user and cell.value != 0:
                    bg, fg = self.BG_PEACH, self.SAGE_DARK
                elif cell.is_fixed:
                    bg, fg = self.BG_PEACH, self.ESPRESSO
                else:
                    bg, fg = self.BG_MINT_CREAM, self.SAGE_DARK

                lbl.config(bg=bg, fg=fg)

    def _update_timer(self) -> None:
        if not self.game.finished:
            secs = self.game.get_elapsed_seconds()
            mins, s = divmod(secs, 60)
            self.timer_label.config(text=f"Time: {mins:02d}:{s:02d}")
        self.root.after(1000, self._update_timer)


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuUI(root)
    root.mainloop()