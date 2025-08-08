import tkinter as tk
from tkinter import messagebox
import random

class SudokuGenerator:
    def __init__(self, level):
        self.solution = [[0] * 9 for _ in range(9)]
        self.level = level
        self.fill_board()
        self.puzzle = self.create_puzzle()

    def fill_board(self):
        def is_valid(num, row, col):
            for i in range(9):
                if self.solution[row][i] == num or self.solution[i][col] == num:
                    return False
            start_row, start_col = 3 * (row // 3), 3 * (col // 3)
            for i in range(3):
                for j in range(3):
                    if self.solution[start_row + i][start_col + j] == num:
                        return False
            return True

        def fill():
            for i in range(9):
                for j in range(9):
                    if self.solution[i][j] == 0:
                        nums = list(range(1, 10))
                        random.shuffle(nums)
                        for num in nums:
                            if is_valid(num, i, j):
                                self.solution[i][j] = num
                                if fill():
                                    return True
                                self.solution[i][j] = 0
                        return False
            return True

        fill()

    def create_puzzle(self):
        level_map = {"Easy": 35, "Medium": 45, "Hard": 55}
        puzzle = [row[:] for row in self.solution]
        cells_to_remove = level_map.get(self.level, 35)
        count = 0
        while count < cells_to_remove:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if puzzle[row][col] != 0:
                puzzle[row][col] = 0
                count += 1
        return puzzle

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game ☀️")
        self.entries = []
        self.difficulty = tk.StringVar(value="Easy")
        self.player_name = ""
        self.points = 0

        self.root.configure(bg="#f0f9ff")
        self.ask_player_name()
        self.build_ui()

    def ask_player_name(self):
        def submit_name():
            name = name_entry.get().strip()
            if name:
                self.player_name = name
                popup.destroy()
            else:
                messagebox.showwarning("Oops!", "Please enter a name.")

        popup = tk.Toplevel(self.root)
        popup.title("Welcome!")
        popup.geometry("300x130")
        popup.configure(bg="#f0f9ff")
        tk.Label(popup, text="What's your name?", font=('Arial', 12), bg="#f0f9ff").pack(pady=10)
        name_entry = tk.Entry(popup, font=('Arial', 12))
        name_entry.pack(pady=5)
        name_entry.focus()
        tk.Button(popup, text="Start Game", font=('Arial', 10), bg="#aee1f9", command=submit_name).pack(pady=10)
        popup.grab_set()
        self.root.wait_window(popup)

    def build_ui(self):
        control_frame = tk.Frame(self.root, bg="#f0f9ff")
        control_frame.pack(pady=10)

        tk.Label(control_frame, text="Difficulty:", bg="#f0f9ff", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        tk.OptionMenu(control_frame, self.difficulty, "Easy", "Medium", "Hard").pack(side=tk.LEFT, padx=5)

        tk.Button(control_frame, text="🎲 New Game", bg="#aee1f9", font=('Arial', 10), command=self.new_game).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="✅ Check Solution", bg="#aee1f9", font=('Arial', 10), command=self.check_solution).pack(side=tk.LEFT, padx=5)

        self.info_label = tk.Label(self.root, text="", font=('Arial', 12), bg="#f0f9ff", fg="#333333")
        self.info_label.pack(pady=5)

        self.grid_frame = tk.Frame(self.root, bg="#f0f9ff")
        self.grid_frame.pack(pady=10)

        for i in range(9):
            row = []
            for j in range(9):
                e = tk.Entry(self.grid_frame, width=2, font=('Arial', 18), justify='center', relief='ridge', bd=2)
                e.grid(row=i, column=j, padx=2, pady=2, ipadx=5, ipady=5)
                e.config(bg="white", fg="#333333", disabledbackground="#d9f0ff", disabledforeground="#333333")
                row.append(e)
            self.entries.append(row)

        self.new_game()

    def new_game(self):
        generator = SudokuGenerator(self.difficulty.get())
        self.solution = generator.solution
        self.puzzle = generator.puzzle

        for i in range(9):
            for j in range(9):
                entry = self.entries[i][j]
                entry.config(state='normal')
                entry.delete(0, tk.END)
                value = self.puzzle[i][j]
                if value != 0:
                    entry.insert(0, str(value))
                    entry.config(state='disabled')
                else:
                    entry.config(bg="white")

        self.info_label.config(text=f"👤 Player: {self.player_name}    ⭐ Points: {self.points}")

    def check_solution(self):
        # First, get the current state of the board
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                entry = self.entries[i][j]
                value = entry.get()
                if not value.isdigit() or not (1 <= int(value) <= 9):
                    messagebox.showerror("Oops!", "Please fill all cells with numbers 1-9.")
                    return
                row.append(int(value))
            board.append(row)
        
        # Check if the solution follows Sudoku rules
        if not self.is_valid_solution(board):
            messagebox.showerror("Oops!", "Solution is not correct. Try again!")
            return
            
        # Check if the solution matches the generated puzzle
        for i in range(9):
            for j in range(9):
                if board[i][j] != self.solution[i][j]:
                    messagebox.showerror("Oops!", "Solution is not correct. Try again!")
                    return

        difficulty_score = {"Easy": 10, "Medium": 20, "Hard": 30}
        earned = difficulty_score.get(self.difficulty.get(), 10)
        self.points += earned

        messagebox.showinfo("🎉 Correct!", f"Nice job, {self.player_name}! You earned {earned} points.")
        self.info_label.config(text=f"👤 Player: {self.player_name}    ⭐ Points: {self.points}")

        if messagebox.askyesno("New Game?", "Would you like to play another round?"):
            self.new_game()
    
    def is_valid_solution(self, board):
        # Check rows
        for i in range(9):
            if len(set(board[i])) != 9:
                return False
                
        # Check columns
        for j in range(9):
            column = [board[i][j] for i in range(9)]
            if len(set(column)) != 9:
                return False
                
        # Check 3x3 boxes
        for box_row in range(3):
            for box_col in range(3):
                box = []
                for i in range(3):
                    for j in range(3):
                        box.append(board[box_row*3 + i][box_col*3 + j])
                if len(set(box)) != 9:
                    return False
                    
        return True

def main():
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
