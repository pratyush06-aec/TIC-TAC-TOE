import unittest                        # Import unittest module for testing framework
from unittest.mock import patch       # Import patch to mock functions like input and sys.exit
from main import play_game            # Import your game function to test

class TestTicTacToe(unittest.TestCase):  # Define test class inheriting unittest.TestCase

    @patch('builtins.input', side_effect=[
        "Alice",             # Simulate player name input
        "top-M", "mid-M", "top-L", "mid-L", "top-R"  # Simulate moves where Player X wins
    ])
    @patch('sys.exit')        # Mock sys.exit so it doesn't actually exit during tests
    def test_player_x_wins(self, mock_exit, mock_input):
        play_game()            # Run the game with mocked inputs
        mock_exit.assert_called_once_with(1)  # Check sys.exit(1) was called once at game end

    @patch('builtins.input', side_effect=[
        "Bob",                # Player name input
        "top-M", "mid-M", "top-L", "mid-L", 
        "down-L", "down-M", "mid-R", "top-R", "down-R"  # Moves leading to a tie game
    ])
    @patch('sys.exit')        # Mock sys.exit to avoid exiting the test process
    def test_game_tie(self, mock_exit, mock_input):
        play_game()            # Run game logic
        mock_exit.assert_called_once_with(1)  # Ensure sys.exit called on tie

    @patch('builtins.input', side_effect=[
        "Char1ie"             # Invalid player name (contains digits)
    ])
    def test_invalid_name(self, mock_input):
        with self.assertRaises(ValueError):  # Expect a ValueError to be raised for invalid names
            play_game()

    @patch('builtins.input', side_effect=[
        "Eve",
        "invalid-key"          # Invalid move key (not on board)
    ])
    def test_invalid_move(self, mock_input):
        with self.assertRaises(KeyError):   # Expect a KeyError raised for invalid moves
            play_game()

if __name__ == "__main__":
    unittest.main()             # Run the tests when script is executed directly
