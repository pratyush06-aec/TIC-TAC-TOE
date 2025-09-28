import tkinter as tk                    # Import the Tkinter GUI library
from tkinter import messagebox          # Import for popup dialog messages

class TicTacToeGUI:
    def __init__(self):
        self.window = tk.Tk()                   # Create the main application window
        self.window.title("Tic Tac Toe")        # Set the window title

        # Game setup: initialize player names, mark, who's turn, and timer
        self.player1 = "Player 1"               # Default Player 1 name (can be customized)
        self.player2 = "Player 2"               # Default Player 2 name (can be customized)
        self.turn = 'X'                         # 'X' always starts
        self.current_player = self.player1      # Keep track of current player's name
        self.time_left = 10                     # Seconds per turn

        # Store game state and widgets
        self.board = {f"{row},{col}": " " for row in range(3) for col in range(3)} # Empty board as dict with string keys like '1,2'
        self.buttons = {}                       # Will hold button widgets for each cell

        # Add and place status and timer labels to the GUI
        self.status_label = tk.Label(self.window, text=f"{self.current_player}'s turn ({self.turn})")
        self.status_label.grid(row=0, column=0, columnspan=3)   # Top label: who moves next

        self.timer_label = tk.Label(self.window, text=f"Time left: {self.time_left}s")
        self.timer_label.grid(row=1, column=0, columnspan=3)    # Timer label just below status

        self.create_board()      # Create the 3x3 grid of buttons
        self.countdown()         # Start the turn timer

        self.window.mainloop()   # Start the Tkinter event loop

    def create_board(self):
        # Create and grid Buttons for each cell in the 3x3 board
        for row in range(3):
            for col in range(3):
                key = f"{row},{col}"   # Dict key like '0,2'
                btn = tk.Button(self.window, text=" ", width= 10, height= 5,
                                command=lambda r=row, c=col: self.on_click(r, c))  # When clicked, call on_click()
                btn.grid(row=row+2, column=col)  # Offset rows by +2 due to labels
                self.buttons[key] = btn         # Save button in dict by its key

    def countdown(self):
        # Runs every second to update the per-turn timer
        if self.time_left > 0:
            self.timer_label.config(text=f"Time left: {self.time_left}s")  # Show time
            self.time_left -= 1
            self.window.after(1000, self.countdown)  # Call this again in 1s
        else:
            # If time is up, announce, forfeit the turn, and switch player
            messagebox.showinfo("Time's up!", f"{self.current_player} ran out of time! Turn forfeited.")
            self.toggle_turn()
            self.time_left = 10
            self.countdown()  # Start timer for the new turn

    def on_click(self, row, col):
        # Handles a player's move/click on a cell
        key = f"{row},{col}"
        if self.board[key] == " ":
            self.board[key] = self.turn                  # Record the move
            self.buttons[key].config(text=self.turn)     # Update button label to X or 0
            if self.check_winner():                      # Check if move wins the game
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")  # Announce winner
                self.window.destroy()                    # Close the window
            elif all(value != " " for value in self.board.values()):  # Check for tie
                messagebox.showinfo("Game Over", "It's a tie!")
                self.window.destroy()
            else:
                self.toggle_turn()                       # Switch turn
                self.time_left = 10                      # Reset timer
        else:
            # If cell is already filled, warn the player
            messagebox.showwarning("Invalid Move", "That spot is already taken.")

    def toggle_turn(self):
        # Switch the current turn and update status label
        if self.turn == 'X':
            self.turn = '0'
            self.current_player = self.player2
        else:
            self.turn = 'X'
            self.current_player = self.player1
        self.status_label.config(text=f"{self.current_player}'s turn ({self.turn})")

    def check_winner(self):
        # Checks all rows, columns, and diagonals for a win
        wins = [
            ["0,0", "0,1", "0,2"],  # Top row
            ["1,0", "1,1", "1,2"],  # Middle row
            ["2,0", "2,1", "2,2"],  # Bottom row
            ["0,0", "1,0", "2,0"],  # Left column
            ["0,1", "1,1", "2,1"],  # Middle column
            ["0,2", "1,2", "2,2"],  # Right column
            ["0,0", "1,1", "2,2"],  # Diagonal top-left to bottom-right
            ["0,2", "1,1", "2,0"]   # Diagonal top-right to bottom-left
        ]
        for line in wins:
            marks = [self.board[pos] for pos in line]
            if marks[0] == marks[1] == marks[2] != " ":
                return True                     # Found 3 of the same and not blank
        return False                            # No win found

if __name__ == "__main__":
    TicTacToeGUI()      # Runs the game if the script is executed directly
