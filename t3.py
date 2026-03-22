import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic Tac Toe")
        self.current_player = "X"  # Human player
        self.board = [""] * 9
        self.buttons = []

        # Create game board
        for i in range(3):
            for j in range(3):
                button = tk.Button(
                    self.window,
                    text="",
                    font=("Arial", 20),
                    width=6,
                    height=3,
                    command=lambda row=i, col=j: self.button_click(row, col),
                )
                button.grid(row=i, column=j)
                self.buttons.append(button)

        # Reset button
        reset_btn = tk.Button(
            self.window, text="Reset", font=("Arial", 12), command=self.reset_game
        )
        reset_btn.grid(row=3, column=1)

        self.window.mainloop()

    def button_click(self, row, col):
        index = row * 3 + col

        if self.board[index] == "":
            self.board[index] = "X"
            self.buttons[index].config(text="X")

            if self.check_winner("X"):
                messagebox.showinfo("Game Over", "You win!")
                self.reset_game()
                return
            elif "" not in self.board:
                messagebox.showinfo("Game Over", "It's a tie!")
                self.reset_game()
                return

            # AI's turn using Minimax with Alpha-Beta pruning
            self.ai_move()

            if self.check_winner("O"):
                messagebox.showinfo("Game Over", "AI wins!")
                self.reset_game()
            elif "" not in self.board:
                messagebox.showinfo("Game Over", "It's a tie!")
                self.reset_game()

    def ai_move(self):
        best_score = float("-inf")
        best_move = -1
        alpha = float("-inf")
        beta = float("inf")

        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "O"
                score = self.minimax(False, alpha, beta)
                self.board[i] = ""

                if score > best_score:
                    best_score = score
                    best_move = i

                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break

        self.board[best_move] = "O"
        self.buttons[best_move].config(text="O")

    def minimax(self, is_maximizing, alpha, beta):
        # Base cases
        if self.check_winner("O"):
            return 1
        if self.check_winner("X"):
            return -1
        if "" not in self.board:
            return 0

        if is_maximizing:  # AI's turn (O)
            best_score = float("-inf")
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = "O"
                    score = self.minimax(False, alpha, beta)
                    self.board[i] = ""
                    best_score = max(best_score, score)
                    alpha = max(alpha, best_score)
                    if beta <= alpha:
                        break
            return best_score
        else:  # Human's turn (X)
            best_score = float("inf")
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = "X"
                    score = self.minimax(True, alpha, beta)
                    self.board[i] = ""
                    best_score = min(best_score, score)
                    beta = min(beta, best_score)
                    if beta <= alpha:
                        break
            return best_score

    def check_winner(self, player):
        # Check rows
        for i in range(0, 9, 3):
            if self.board[i] == self.board[i + 1] == self.board[i + 2] == player:
                return True

        # Check columns
        for i in range(3):
            if self.board[i] == self.board[i + 3] == self.board[i + 6] == player:
                return True

        # Check diagonals
        if self.board[0] == self.board[4] == self.board[8] == player:
            return True
        if self.board[2] == self.board[4] == self.board[6] == player:
            return True

        return False

    def reset_game(self):
        self.board = [""] * 9
        for button in self.buttons:
            button.config(text="")
        self.current_player = "X"


if __name__ == "__main__":
    game = TicTacToe()
