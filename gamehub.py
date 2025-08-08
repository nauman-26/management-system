import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def run_sudoku():
    try:
        import sudoku
        sudoku.main()
    except ImportError:
        tk.messagebox.showerror("Error", "Sudoku game module not found!")
    except Exception as e:
        tk.messagebox.showerror("Error", f"An error occurred:\n{e}")

def run_tictactoe():
    try:
        import tictactoe
        tictactoe.start_menu()
    except ImportError:
        tk.messagebox.showerror("Error", "Tic Tac Toe game module not found!")
    except Exception as e:
        tk.messagebox.showerror("Error", f"An error occurred:\n{e}")

def run_snake():
    try:
        import snake
        snake.main()
    except ImportError:
        tk.messagebox.showerror("Error", "Snake game module not found!")
    except Exception as e:
        tk.messagebox.showerror("Error", f"An error occurred:\n{e}")

def main_menu():
    app = ttk.Window(themename="flatly")
    app.title("🎮 Game Hub Launcher")
    app.geometry("360x300")
    app.configure(padx=20, pady=20)

    # Title
    ttk.Label(
        app,
        text="🎮 Welcome to Game Hub",
        font=("Helvetica", 18, "bold"),
        bootstyle="info"
    ).pack(pady=25)

    # Buttons for games
    ttk.Button(
        app,
        text="🧩 Play Sudoku",
        bootstyle="primary",
        width=25,
        command=lambda: [app.destroy(), run_sudoku()]
    ).pack(pady=10)

    ttk.Button(
        app,
        text="❌ Play Tic Tac Toe",
        bootstyle="warning",
        width=25,
        command=lambda: [app.destroy(), run_tictactoe()]
    ).pack(pady=10)

    ttk.Button(
        app,
        text="🐍 Play Snake",
        bootstyle="success",
        width=25,
        command=lambda: [app.destroy(), run_snake()]
    ).pack(pady=10)

    # Exit
    ttk.Button(
        app,
        text="🚪 Quit",
        bootstyle="danger",
        width=25,
        command=app.destroy
    ).pack(pady=20)

    app.mainloop()

if __name__ == "__main__":
    main_menu()
