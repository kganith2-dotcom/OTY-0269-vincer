import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import plotly.express as px
import streamlit as st
from src.data_engine.grid_contract import GridSpec
from src.simulation.environment import make_synthetic_demo_environment
from src.simulation.spread_prototype import simulate
from src.evaluation.metrics import burned_area_hectares, state_counts
from src.simulation.states import UNBURNED, BURNING, BURNED

st.set_page_config(page_title="FIRELINE AI 360", page_icon="🔥", layout="wide")
st.title("🔥 FIRELINE AI 360")
st.caption("Trust-aware wildfire simulation and decision-support prototype")
st.error(
    "DEMONSTRATION ONLY: Synthetic environmental layers and an uncalibrated "
    "spread prototype are active. This is not a real-world fire forecast."
)
spec = GridSpec()
with st.sidebar:
    st.header("Simulation controls")
    steps = st.slider("Steps (10 minutes each)", 1, 36, 12)
    seed = st.number_input("Random seed", 0, 999999, 42)
    run = st.button("Run demo", type="primary")

if "history" not in st.session_state or run:
    env = make_synthetic_demo_environment(spec, int(seed))
    st.session_state.history = simulate(env, int(steps), int(seed))

history = st.session_state.history
t = st.slider("Simulation time step", 0, len(history)-1, len(history)-1)
grid = history[t]
counts = state_counts(grid)
a, b, c = st.columns(3)
a.metric("Elapsed time", f"{t * spec.step_minutes} min")
b.metric("Burned + burning cells", counts["burning_or_burned_cells"])
c.metric("Affected area", f"{burned_area_hectares(grid):.1f} ha")

label_grid = np.select(
    [grid == UNBURNED, grid == BURNING, grid == BURNED],
    ["Unburned", "Burning", "Burned"], default="Other"
)
fig = px.imshow(label_grid, aspect="equal", title="64 × 64 simulation grid",
    color_discrete_map={"Unburned":"#315C43","Burning":"#FF5638","Burned":"#333333","Other":"#888888"})
fig.update_layout(height=650)
st.plotly_chart(fig, use_container_width=True)
st.info(
    "One cell represents 100 m × 100 m = 1 hectare. Each transition represents "
    "10 minutes. Synthetic demo outputs must not be submitted as measured accuracy."
)
