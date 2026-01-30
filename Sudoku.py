import tkinter as tk
from tkinter import messagebox
import random
import copy

GRID_SIZE = 9
SUBGRID = 3

class Sudoku:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game")

        self.cells = [[None]*9 for _ in range(9)]
        self.board = self.generate_puzzle()

        self.create_grid()
        self.create_buttons()

    def create_grid(self):
        frame = tk.Frame(self.root)
        frame.pack()

        for r in range(9):
            for c in range(9):
                e = tk.Entry(frame, width=2, font=("Arial", 18),
                             justify="center")
                e.grid(row=r, column=c, padx=1, pady=1)

                if self.board[r][c] != 0:
                    e.insert(0, str(self.board[r][c]))
                    e.config(state="disabled", disabledforeground="black")

                if (r//3 + c//3) % 2 == 0:
                    e.config(bg="#e6f2ff")

                self.cells[r][c] = e

    def create_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Check", command=self.check).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Solve", command=self.solve).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Reset", command=self.reset).pack(side="left", padx=5)

    def generate_puzzle(self):
        board = [[0]*9 for _ in range(9)]
        self.solve_board(board)

        solution = copy.deepcopy(board)
        for _ in range(45):
            r, c = random.randint(0,8), random.randint(0,8)
            board[r][c] = 0

        self.solution = solution
        return board

    def solve_board(self, board):
        empty = self.find_empty(board)
        if not empty:
            return True

        r, c = empty
        nums = list(range(1,10))
        random.shuffle(nums)

        for num in nums:
            if self.valid(board, num, r, c):
                board[r][c] = num
                if self.solve_board(board):
                    return True
                board[r][c] = 0
        return False

    def valid(self, board, num, r, c):
        if num in board[r]:
            return False

        for i in range(9):
            if board[i][c] == num:
                return False

        box_x = (c // 3) * 3
        box_y = (r // 3) * 3
        for i in range(box_y, box_y+3):
            for j in range(box_x, box_x+3):
                if board[i][j] == num:
                    return False

        return True

    def find_empty(self, board):
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    return r, c
        return None

    def check(self):
        for r in range(9):
            for c in range(9):
                val = self.cells[r][c].get()
                if val == "" or int(val) != self.solution[r][c]:
                    messagebox.showerror("Sudoku", "Incorrect solution!")
                    return
        messagebox.showinfo("Sudoku", "Congratulations! Puzzle solved.")

    def solve(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].config(state="normal")
                self.cells[r][c].delete(0, tk.END)
                self.cells[r][c].insert(0, str(self.solution[r][c]))
                self.cells[r][c].config(state="disabled")

    def reset(self):
        self.root.destroy()
        root = tk.Tk()
        Sudoku(root)
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    Sudoku(root)
    root.mainloop()
