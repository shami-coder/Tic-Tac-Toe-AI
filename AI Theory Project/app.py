import streamlit as st
from game import check_winner, is_draw, computer_move

st.set_page_config(page_title="Tic-Tac-Toe", page_icon="🕹️")


st.markdown("""
<style>
.stApp {
    background: linear-gradient(-45deg, #ffd6e7, #e3d4ff, #cdeaff, #fff1c9);
    background-size: 400% 400%;
    animation: colors 10s ease infinite;
}
@keyframes colors {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
@keyframes float {
    50% {transform: translateY(-8px);}
}
@keyframes pop {
    0% {transform: scale(0.3) rotate(-25deg);}
    70% {transform: scale(1.15) rotate(5deg);}
    100% {transform: scale(1);}
}
.stApp h1, .stApp h3, .stApp p {color: #4a2350;}
h1 {text-align: center; animation: float 3s ease-in-out infinite;}
div.stButton > button {
    width: 100%;
    min-height: 90px;
    border-radius: 25px;
    border: 3px solid #ff8fb1;
    background: white;
    box-shadow: 0 6px 0 #ff8fb1;
    transition: 0.2s;
}
div.stButton > button:hover {transform: translateY(-5px) scale(1.04);}
div.stButton > button:disabled {opacity: 1; background: #fff5f9;}
div.stButton > button p {font-size: 40px; font-weight: 900;}
.card {
    background: white;
    border-radius: 18px;
    padding: 10px;
    text-align: center;
    color: #4a2350;
    margin-bottom: 20px;
}
.card b {font-size: 28px;}
</style>
""", unsafe_allow_html=True)


def next_round():
    st.session_state.board = [" "] * 9
    st.session_state.result = ""
    st.session_state.last = []
    st.session_state.round += 1

def reset_game():
    st.session_state.round = 0
    st.session_state.you = 0
    st.session_state.computer = 0
    st.session_state.draws = 0
    st.session_state.quit = False
    next_round()

def quit_game():
    st.session_state.quit = True

def play(i):
    board = st.session_state.board
    before = board.copy()
    board[i] = "X"

    if check_winner(board, "X"):
        st.session_state.result = "You win! 🎉"
        st.session_state.you += 1
    elif is_draw(board):
        st.session_state.result = "It's a draw! 🤝"
        st.session_state.draws += 1
    else:
        computer_move(board)
        if check_winner(board, "O"):
            st.session_state.result = "Computer wins! 🤖"
            st.session_state.computer += 1
        elif is_draw(board):
            st.session_state.result = "It's a draw! 🤝"
            st.session_state.draws += 1


    st.session_state.last = [n for n in range(9) if board[n] != before[n]]

def card(column, title, value):
    column.markdown(f"<div class='card'>{title}<br><b>{value}</b></div>",
                    unsafe_allow_html=True)


if "board" not in st.session_state:
    reset_game()

st.title("🎀 Tic-Tac-Toe 🎀")

c1, c2, c3, c4 = st.columns(4)
card(c1, "🔁 Round", st.session_state.round)
card(c2, "❌ You", st.session_state.you)
card(c3, "⭕ Computer", st.session_state.computer)
card(c4, "🤝 Draws", st.session_state.draws)

if st.session_state.quit:
    st.subheader("Thanks for playing! 👋")
    st.button("Play again", on_click=reset_game)
    st.stop()

# pop animation for the newest moves
for n in st.session_state.last:
    st.markdown(f"<style>.st-key-box{n} button {{animation: pop 0.5s;}}</style>",
                unsafe_allow_html=True)

symbols = {" ": "🔥", "X": "❌", "O": "⭕"}
result = st.session_state.result

for row in range(3):
    columns = st.columns(3)
    for col in range(3):
        i = row * 3 + col
        mark = st.session_state.board[i]
        columns[col].button(symbols[mark], key=f"box{i}", on_click=play,
                            args=(i,), disabled=mark != " " or result != "")

if result:
    st.subheader(result)
    if result == "You win! 🎉":
        st.balloons()
    st.button("Next round ➡️", on_click=next_round)
    st.button("Quit 🚪", on_click=quit_game)