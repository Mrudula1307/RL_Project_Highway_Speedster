import streamlit as st
import numpy as np
import time
import random

# --- GAME CONFIG ---
LANES = 3
ROAD_HEIGHT = 10
CAR_EMOJI = "🏎️"
OBSTACLE_EMOJI = "🚛"
EMPTY_FIELD = "  "

# --- INITIALIZATION ---
if 'car_pos' not in st.session_state:
    st.session_state.car_pos = 1  # Start in middle lane (0, 1, 2)
if 'obstacles' not in st.session_state:
    st.session_state.obstacles = [] # List of [lane, row]
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'game_over' not in st.session_state:
    st.session_state.game_over = False

# --- GAME LOGIC ---
def move_left():
    if st.session_state.car_pos > 0:
        st.session_state.car_pos -= 1

def move_right():
    if st.session_state.car_pos < LANES - 1:
        st.session_state.car_pos += 1

def reset_game():
    st.session_state.car_pos = 1
    st.session_state.obstacles = []
    st.session_state.score = 0
    st.session_state.game_over = False

# --- UI LAYOUT ---
st.title("🛣️ Streamlit Highway Speedster")
st.write(f"**Score:** {st.session_state.score}")

# Controls
col1, col2, col3 = st.columns(3)
with col1:
    st.button("⬅️ Left", on_click=move_left, use_container_width=True)
with col2:
    if st.button("🔄 Reset", use_container_width=True):
        reset_game()
with col3:
    st.button("Right ➡️", on_click=move_right, use_container_width=True)

# Game Display Placeholder
game_window = st.empty()

# --- THE GAME LOOP ---
if not st.session_state.game_over:
    # 1. Move existing obstacles down
    new_obstacles = []
    for obs in st.session_state.obstacles:
        lane, row = obs
        if row < ROAD_HEIGHT - 1:
            new_obstacles.append([lane, row + 1])
        else:
            st.session_state.score += 1 # Point for successfully dodging
    
    # 2. Spawn new obstacles
    if random.random() < 0.3: # 30% chance to spawn
        new_obstacles.append([random.randint(0, LANES - 1), 0])
    
    st.session_state.obstacles = new_obstacles

    # 3. Collision Detection
    for obs in st.session_state.obstacles:
        if obs[0] == st.session_state.car_pos and obs[1] == ROAD_HEIGHT - 1:
            st.session_state.game_over = True

    # 4. Render Road
    road_grid = []
    for r in range(ROAD_HEIGHT):
        row_display = ["|"] * (LANES + 1)
        # Fill obstacles
        for obs in st.session_state.obstacles:
            if obs[1] == r:
                row_display.insert(obs[0] + 1, OBSTACLE_EMOJI)
                row_display.pop()
        
        # Fill player car
        if r == ROAD_HEIGHT - 1:
            row_display[st.session_state.car_pos + 1] = CAR_EMOJI
            
        road_grid.append("  ".join(row_display))

    # Output to Streamlit
    game_window.code("\n".join(road_grid))

    if st.session_state.game_over:
        st.error(f"💥 CRASHED! Final Score: {st.session_state.score}")
        st.button("Try Again", on_click=reset_game)
    else:
        # Auto-refresh the app to keep the game moving
        time.sleep(0.3)
        st.rerun()
