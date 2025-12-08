# streamlit_app.py
import streamlit as st
from src.game import TicTacToe, INDEX_TO_NAMED_KEYS

st.set_page_config(page_title="Tic-Tac-Toe — Streamlit", layout="centered")

st.title("Tic-Tac-Toe — Play in your browser 🎮")

# Initialize game in session state once
if "game" not in st.session_state:
    st.session_state.game = TicTacToe()

game: TicTacToe = st.session_state.game

# Controls row
col_left, col_right = st.columns([1, 3])
with col_left:
    if st.button("New Game"):
        game.new_game()
        # ensure state persists
        st.session_state.game = game
        st.experimental_rerun()

with col_right:
    if game.winner:
        if game.winner == "Draw":
            st.success("It's a draw! ♻️")
        else:
            st.success(f"Winner: {game.winner} 🎉")
    else:
        st.info(f"Turn: {game.turn}")

st.markdown("---")

# Helper to display a single cell
def cell_label_from_index(idx: int):
    board = game.get_board_list()
    cell = board[idx]
    return cell if cell != " " else ""

# Render board as 3x3
for r in range(3):
    cols = st.columns(3)
    for c in range(3):
        idx = r * 3 + c
        label = cell_label_from_index(idx)
        disabled = (label != "") or (game.winner is not None)
        # Use the named key as the button key to avoid collisions across reruns
        btn_key = f"cell_{idx}"
        if cols[c].button(label or " ", key=btn_key, disabled=disabled):
            # When clicked, call make_move using "row,col" format
            pos_key = f"{r},{c}"
            try:
                res = game.make_move(pos_key)
                # Update session state to persist changes
                st.session_state.game = game
            except KeyError as e:
                st.warning(str(e))
            except ValueError as e:
                st.error(str(e))
            # rerun to refresh UI
            # st.experimental_rerun()

st.markdown("---")

# Debug / state view (optional)
with st.expander("Game state (debug)"):
    st.json(game.as_dict())

# Short help / instructions
st.markdown(
    """
**How to play**  
- Click any empty cell to place the current mark (X starts).  
- `New Game` resets the board.  
- This UI uses the same core game engine as your CLI and Tkinter versions (shared code in `src/game.py`).
"""
)

# Footer: quick links / notes
st.caption("Tip: If you want an AI opponent or a per-turn timer, I can add them next — say the word! 🚀")
