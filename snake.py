import tkinter as tk
from tkinter import messagebox
import random

GRID_SIZE = 20
GAME_WIDTH = 600
GAME_HEIGHT = 400
SPEED = 100  # Lower = faster

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Snake Arena")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=GAME_WIDTH, height=GAME_HEIGHT, bg="#e8f4fc")
        self.canvas.pack()
        self.canvas.focus_set()  # <-- Important! Set focus to receive key events

        self.snake = [(5, 5), (4, 5)]
        self.direction = "Right"
        self.food = None
        self.score = 0
        self.obstacles = []
        self.running = True

        self.draw_walls_and_obstacles()
        self.draw_snake()
        self.spawn_food()

        self.root.bind("<KeyPress>", self.change_direction)
        self.update_game()

    def draw_block(self, x, y, color, tag=None):
        self.canvas.create_rectangle(
            x * GRID_SIZE, y * GRID_SIZE,
            x * GRID_SIZE + GRID_SIZE, y * GRID_SIZE + GRID_SIZE,
            fill=color, outline="white", tags=tag
        )

    def draw_walls_and_obstacles(self):
        # Draw border walls
        for x in range(0, GAME_WIDTH, GRID_SIZE):
            self.draw_block(x // GRID_SIZE, 0, "black", tag="wall")
            self.draw_block(x // GRID_SIZE, (GAME_HEIGHT - GRID_SIZE) // GRID_SIZE, "black", tag="wall")
            self.obstacles.append((x // GRID_SIZE, 0))
            self.obstacles.append((x // GRID_SIZE, (GAME_HEIGHT - GRID_SIZE) // GRID_SIZE))

        for y in range(0, GAME_HEIGHT, GRID_SIZE):
            self.draw_block(0, y // GRID_SIZE, "black", tag="wall")
            self.draw_block((GAME_WIDTH - GRID_SIZE) // GRID_SIZE, y // GRID_SIZE, "black", tag="wall")
            self.obstacles.append((0, y // GRID_SIZE))
            self.obstacles.append(((GAME_WIDTH - GRID_SIZE) // GRID_SIZE, y // GRID_SIZE))

        # Internal obstacles
        for i in range(10, 15):
            self.draw_block(i, 8, "black", tag="wall")
            self.obstacles.append((i, 8))
        for i in range(5, 10):
            self.draw_block(15, i, "black", tag="wall")
            self.obstacles.append((15, i))
        for i in range(20, 25):
            self.draw_block(i, 12, "black", tag="wall")
            self.obstacles.append((i, 12))

    def draw_snake(self):
        self.canvas.delete("snake")
        for x, y in self.snake:
            self.draw_block(x, y, "#2ecc71", tag="snake")

    def draw_food(self):
        self.canvas.delete("food")
        if self.food:
            x, y = self.food
            self.draw_block(x, y, "red", tag="food")

    def spawn_food(self):
        while True:
            x = random.randint(1, (GAME_WIDTH // GRID_SIZE) - 2)
            y = random.randint(1, (GAME_HEIGHT // GRID_SIZE) - 2)
            if (x, y) not in self.snake and (x, y) not in self.obstacles:
                self.food = (x, y)
                self.draw_food()
                break

    def change_direction(self, event):
        key = event.keysym
        opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if key in opposites and opposites[key] != self.direction:
            self.direction = key

    def update_game(self):
        if not self.running:
            return

        head_x, head_y = self.snake[0]
        move = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0)
        }
        dx, dy = move[self.direction]
        new_head = (head_x + dx, head_y + dy)

        # Check collisions with self or obstacles
        if (new_head in self.snake) or (new_head in self.obstacles):
            self.end_game()
            return

        self.snake = [new_head] + self.snake

        # Check if food eaten
        if new_head == self.food:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()  # Remove tail if no food eaten

        self.draw_snake()
        self.draw_food()
        self.root.after(SPEED, self.update_game)

    def end_game(self):
        self.running = False
        messagebox.showinfo("Game Over", f"💀 Game Over! Your score: {self.score}")

        def restart():
            self.root.destroy()
            main()

        def quit_game():
            self.root.quit()

        popup = tk.Toplevel()
        popup.title("Game Over")
        popup.geometry("250x150")
        popup.configure(bg="#fbeee6")

        tk.Label(popup, text="Game Over!", font=('Arial', 14, 'bold'), bg="#fbeee6").pack(pady=10)
        tk.Label(popup, text=f"Score: {self.score}", font=('Arial', 12), bg="#fbeee6").pack(pady=5)
        tk.Button(popup, text="🔄 Play Again", command=restart, width=15, bg="#ade1f9").pack(pady=5)
        tk.Button(popup, text="❌ Quit", command=quit_game, width=15, bg="#f9a1a1").pack(pady=5)

        popup.grab_set()

def main():
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
