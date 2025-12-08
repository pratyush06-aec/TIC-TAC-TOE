from datetime import datetime, timezone
import sys

# Function to get a greeting based on current UTC time
def get_utc_greeting():
    hour = datetime.now(timezone.utc).hour
    if 5 <= hour < 12:
        return "Good Morning"
    elif 12 <= hour < 17:
        return "Good Afternoon"
    elif 17 <= hour < 21:
        return "Good Evening"
    else:
        return "Good Night"

# Set of special characters not allowed in player names
a = set("!@#$%^&*()_-+=}{]'\'[|:;\"\'<>./?,`~]}")

# Set of digits not allowed in player names
c = set("1234567890")

count = 0  # Move counter for the game

# Get and validate player's name
b = str(input("What's your name?"))

# Raise error if name contains digits
if any(i in c for i in b):
    raise ValueError("Your name can't contain any digits!!!!")

# Raise error if name is empty or only whitespace
elif b.strip() == "":
    raise ValueError("Your name can't contain any special characters!!!!")

# Raise error if name contains any special character
elif any(i in a for i in b):
    raise ValueError("Your name can't contain any special characters!!!!")

# If name is valid, start the game
else:
    print(get_utc_greeting())   # Print time-based greeting
    print(f" Welcome to this game {b}. Let's start!!!!")
    print("TIC-TAC-TOE")

    # Initialize the tic-tac-toe board as a dict, empty spaces
    game_board = {
        'top-M': " ", 'top-L': " ", 'top-R': " ",
        'mid-M': " ", 'mid-L': " ", 'mid-R': " ",
        'down-M': " ", 'down-L': " ", 'down-R': " "
    }

    # Print board state in a readable format
    def print_board(board):
        print(board['top-M'] + ' | ' + board['top-L'] + ' | ' + board['top-R'])
        print("--+---+--")
        print("--+---+--")
        print(board['mid-M'] + ' | ' + board['mid-L'] + ' | ' + board['mid-R'])
        print("--+---+--")
        print(board['down-M'] + ' | ' + board['down-L'] + ' | ' + board['down-R'])
        print("--+---+--")
        print("--+---+--")

    # Function to check for winning conditions
    def check_condition(board):
        condition = [
            ['top-M', 'top-L', 'top-R'],     # first row
            ['mid-M', 'mid-L', 'mid-R'],     # second row
            ['down-M', 'down-L', 'down-R'],  # third row
            ['top-M', 'mid-M', 'down-M'],    # first column
            ['top-L', 'mid-L', 'down-L'],    # second column
            ['top-R', 'mid-R', 'down-R'],    # third column (fixed typo)
            ['top-M', 'mid-L', 'down-R'],    # diagonal1
            ['down-M', 'mid-L', 'top-R'],    # diagonal2
        ]
        # Check if any win condition is met
        for i in condition:
            if (board[i[0]] == board[i[1]] == board[i[2]] != " "):
                return True
        return False

    turn = 'X'  # Start with X

    # Main game loop, up to 9 turns
    for i in range(9):
        count += 1  # Increment turn counter
        print_board(game_board)  # Show board state
        print(f"Turn for {turn}, move on which place ?")
        move = input()  # Get move from user

        # If player enters invalid position key
        if(move not in game_board):
            raise KeyError(f"Hey {b}, you are out of keys.... available for this game. Better luck next time!!!!")
        # If position already taken
        elif(game_board[move] != " "):
            print("This place is already taken. Try another one!!!!")
            continue
        # If position valid and empty, mark it
        elif(game_board[move] == " "): 
            game_board[move] = turn
        else:
            continue  # Redundant (all cases handled above)

        # Starting from fifth move, check for a winner after each move
        if(i >= 4):
            if(check_condition(game_board)):
                print_board(game_board)
                print(f"Player {turn} have won, in {count} rounds!!!!")
                exit(1)  # End program

        # Switch player turn ('X' <-> '0')
        if turn == 'X':
            turn = '0'
        else:
            turn = 'X'

    else:
        # If for-loop finishes (no winner), declare a tie
        print_board(game_board)
        print("Game tied!!!!")
        sys.exit(1)

    # You can add 'except KeyError as k:' below for graceful error handling if needed
