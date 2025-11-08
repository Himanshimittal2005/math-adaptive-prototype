# src/main.py
import streamlit as st
from puzzle_generator import generate_problem
from tracker import Tracker
from adaptive_engine import next_difficulty
import time

st.set_page_config(page_title="Math Adventures", page_icon="🎯")

MAX_PROBLEMS = 10  # Limit session to 10 problems

# ---------- Session State Initialization ----------
if "tracker" not in st.session_state:
    st.session_state.tracker = Tracker()
if "difficulty" not in st.session_state:
    st.session_state.difficulty = None
if "current_problem" not in st.session_state:
    st.session_state.current_problem = None
if "current_answer" not in st.session_state:
    st.session_state.current_answer = None
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "username" not in st.session_state:
    st.session_state.username = ""
if "session_started" not in st.session_state:
    st.session_state.session_started = False
if "problems_solved" not in st.session_state:
    st.session_state.problems_solved = 0

# ---------- Step 1: User Info ----------
if not st.session_state.session_started:
    st.session_state.username = st.text_input("Enter your name:")
    st.session_state.difficulty = st.selectbox("Choose initial difficulty:", ["Easy", "Medium", "Hard"])
    
    if st.button("Start Session") and st.session_state.username:
        st.session_state.session_started = True
        st.session_state.current_problem, st.session_state.current_answer = generate_problem(st.session_state.difficulty)
        st.session_state.start_time = time.time()
        st.rerun()  # works in place of experimental_rerun

# ---------- Step 2: Problem Display ----------
if st.session_state.session_started and st.session_state.problems_solved < MAX_PROBLEMS:
    st.write(f"Hello, {st.session_state.username}!")
    st.write(f"**Difficulty:** {st.session_state.difficulty}")
    st.write(f"Solve: {st.session_state.current_problem}")
    
    # Use unique key each time so input resets
    answer_key = f"answer_input_{st.session_state.problems_solved}"
    user_input = st.text_input("Your answer:", key=answer_key)
    
    if st.button("Submit Answer"):
        try:
            user_answer = float(user_input)
        except:
            st.warning("Enter a valid number.")
        else:
            # Log performance
            time_taken = time.time() - st.session_state.start_time
            st.session_state.tracker.log(
                st.session_state.current_problem,
                st.session_state.current_answer,
                user_answer,
                round(time_taken, 2)
            )
            # Update difficulty
            st.session_state.difficulty = next_difficulty(st.session_state.difficulty, st.session_state.tracker.history)
            # Generate new problem
            st.session_state.current_problem, st.session_state.current_answer = generate_problem(st.session_state.difficulty)
            st.session_state.start_time = time.time()
            st.session_state.problems_solved += 1
            st.rerun()

# ---------- Step 3: End-of-Session Summary ----------
if st.session_state.problems_solved >= MAX_PROBLEMS:
    st.success("🎉 Session Completed!")
    summary = st.session_state.tracker.summary()
    st.write(f"**Total Problems Solved:** {summary['total']}")
    st.write(f"**Correct Answers:** {summary['correct']}")
    st.write(f"**Accuracy:** {summary['accuracy']}%")
    st.write(f"**Average Time per Problem:** {summary['avg_time']}s")

    if st.button("Restart Session"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
