import unittest                                      # Import unittest framework for testing
from unittest.mock import patch                      # Import patch to mock methods like messagebox
import tkinter as tk                                 # Import tkinter for GUI elements

from main import TicTacToeGUI                        # Import TicTacToeGUI class from your main.py


class TestTicTacToeGUI(unittest.TestCase):
    @patch('tkinter.messagebox.showinfo')            # Mock messagebox.showinfo to prevent actual popup during test
    @patch('tkinter.messagebox.showwarning')         # Mock messagebox.showwarning to prevent popup warnings in test
    def test_player_x_wins(self, mock_warning, mock_info):
        # Create an instance of TicTacToeGUI without calling __init__ (to avoid mainloop)
        game = TicTacToeGUI.__new__(TicTacToeGUI)

        # Manually initialize attributes normally set in __init__
        game.window = tk.Tk()                          # Create a Tkinter root window
        game.window.withdraw()                         # Hide the window during tests
        game.player1 = "Player 1"                      # Initialize player 1 name
        game.player2 = "Player 2"                      # Initialize player 2 name
        game.turn = 'X'                                # Set starting turn to 'X' symbol
        game.current_player = game.player1             # Current player is player 1
        game.time_left = 10                            # Starting timer value per move
        # Initialize empty board dictionary with string keys for each cell
        game.board = {f"{r},{c}": " " for r in range(3) for c in range(3)}
        game.buttons = {}                              # Dictionary to hold button widgets

        # Create dummy buttons for each cell (not gridded, so invisible)
        for row in range(3):
            for col in range(3):
                btn = tk.Button(game.window, text=" ")
                key = f"{row},{col}"                   # Use same key scheme as the board
                game.buttons[key] = btn

        # Simulated moves triggering a Player 1 win (top row)
        moves = ["0,0", "1,0", "0,1", "1,1", "0,2"]
        for move in moves:
            r, c = map(int, move.split(','))
            game.on_click(r, c)                        # Simulate button clicks on cells

        # Assert that messagebox.showinfo was called with winning message
        mock_info.assert_any_call("Game Over", "Player Player 1 wins!")

        # Clean up the window to close it after test completes
        game.window.destroy()


if __name__ == "__main__":
    unittest.main()                                  # Run the tests when script executed
