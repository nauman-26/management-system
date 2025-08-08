import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class TicTacToe:
    def __init__(self, root, player1, player2):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("360x420")
        self.root.configure(bg="white")

        self.player_names = {'X': player1, 'O': player2}
        self.turn = 'X'
        self.game_over = False
        self.board = [""] * 9

        ttk.Label(root, text="Tic Tac Toe", font=("Helvetica", 20, "bold"),
                  bootstyle="info", background="white").pack(pady=10)

        self.turn_label = ttk.Label(
            root,
            text=f"Turn: {self.player_names[self.turn]} ({self.turn})",
            font=("Helvetica", 14),
            bootstyle="primary",
            background="white"
        )
        self.turn_label.pack(pady=5)

        self.canvas = tk.Canvas(root, width=300, height=300, bg="white", highlightthickness=0)
        self.canvas.pack(pady=10)

        self.draw_grid()
        self.canvas.bind("<Button-1>", self.handle_click)

    def draw_grid(self):
        # Draw classic black grid lines
        self.canvas.create_line(100, 0, 100, 300, width=4, fill="black")
        self.canvas.create_line(200, 0, 200, 300, width=4, fill="black")
        self.canvas.create_line(0, 100, 300, 100, width=4, fill="black")
        self.canvas.create_line(0, 200, 300, 200, width=4, fill="black")

    def handle_click(self, event):
        if self.game_over:
            return

        col = event.x // 100
        row = event.y // 100
        idx = row * 3 + col

        if self.board[idx] == "":
            self.board[idx] = self.turn
            self.draw_symbol(col, row, self.turn)

            if self.check_winner():
                winner = self.player_names[self.turn]
                messagebox.showinfo("Game Over", f"{winner} ({self.turn}) wins!")
                self.game_over = True
            elif "" not in self.board:
                messagebox.showinfo("Game Over", "It's a Draw!")
                self.game_over = True
            else:
                self.turn = 'O' if self.turn == 'X' else 'X'
                self.turn_label.config(text=f"Turn: {self.player_names[self.turn]} ({self.turn})")

    def draw_symbol(self, col, row, player):
        x_center = col * 100 + 50
        y_center = row * 100 + 50
        color = "blue" if player == "X" else "red"
        self.canvas.create_text(x_center, y_center, text=player, font=("Arial", 72, "bold"), fill=color)

    def check_winner(self):
        wins = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in wins:
            if self.board[a] == self.board[b] == self.board[c] != "":
                self.highlight_winner_line(a, b, c)
                return True
        return False

    def highlight_winner_line(self, a, b, c):
        coords = []
        for idx in (a, b, c):
            row, col = divmod(idx, 3)
            x = col * 100 + 50
            y = row * 100 + 50
            coords.append((x, y))
        self.canvas.create_line(
            coords[0][0], coords[0][1],
            coords[2][0], coords[2][1],
            width=6, fill="lightgreen"
        )

def start_menu():
    start_root = ttk.Window(themename="flatly")
    start_root.title("Tic Tac Toe - Start Menu")
    start_root.geometry("300x300")

    ttk.Label(start_root, text="Tic Tac Toe", font=("Helvetica", 20, "bold"), bootstyle="info").pack(pady=10)

    ttk.Label(start_root, text="Player 1 (X):", font=("Helvetica", 12)).pack()
    p1_var = tk.StringVar()
    ttk.Entry(start_root, textvariable=p1_var, width=25).pack(pady=5)

    ttk.Label(start_root, text="Player 2 (O):", font=("Helvetica", 12)).pack()
    p2_var = tk.StringVar()
    ttk.Entry(start_root, textvariable=p2_var, width=25).pack(pady=5)

    def start():
        p1 = p1_var.get().strip()
        p2 = p2_var.get().strip()
        if not p1 or not p2:
            messagebox.showwarning("Missing Name", "Please enter both player names.")
            return
        start_root.destroy()
        root = tk.Tk()
        TicTacToe(root, p1, p2)
        root.mainloop()

    ttk.Button(start_root, text="Start Game", bootstyle="success", width=20, command=start).pack(pady=20)
    start_root.mainloop()

if __name__ == "__main__":
    start_menu()
