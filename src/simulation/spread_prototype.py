"""Transparent stochastic spread prototype; NOT a Rothermel fire-behaviour model."""
import numpy as np
from src.simulation.states import UNBURNED, BURNING, BURNED

def _wind_alignment(dr, dc, direction_deg):
    # Rows increase south; columns increase east. Direction is degrees clockwise from north.
    bearing = (np.degrees(np.arctan2(dc, -dr)) + 360.0) % 360.0
    delta = np.abs((bearing - direction_deg + 180.0) % 360.0 - 180.0)
    return np.cos(np.radians(delta))

def spread_step(state, env, rng, base_probability=0.12):
    """Advance one model step. Coefficients require calibration on official data."""
    state = np.asarray(state, dtype=np.uint8)
    if state.ndim != 2:
        raise ValueError("state must be a 2D grid")
    nxt = state.copy()
    active = np.argwhere(state == BURNING)
    nxt[state == BURNING] = BURNED

    rows, cols = state.shape
    for r, c in active:
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                rr, cc = r + dr, c + dc
                if not (0 <= rr < rows and 0 <= cc < cols):
                    continue
                if state[rr, cc] != UNBURNED:
                    continue

                align = _wind_alignment(
                    dr, dc, float(env.wind_direction_deg[rr, cc])
                )
                wind_multiplier = np.clip(
                    1.0 + 0.10 * env.wind_speed_m_s[rr, cc] * align, 0.4, 1.8
                )
                # This is a deliberately simple prototype factorisation.
                slope_multiplier = 1.0 + min(env.slope_deg[rr, cc], 45.0) / 90.0
                moisture_multiplier = 1.0 - 0.85 * env.moisture_fraction[rr, cc]
                fuel_multiplier = env.fuel_factor[rr, cc]
                p = np.clip(
                    base_probability * wind_multiplier * slope_multiplier
                    * moisture_multiplier * fuel_multiplier, 0.0, 0.95
                )
                if rng.random() < p:
                    nxt[rr, cc] = BURNING
    return nxt

def initial_state(rows=64, cols=64, ignition=(32, 32)):
    state = np.zeros((rows, cols), dtype=np.uint8)
    state[ignition] = BURNING
    return state

def simulate(env, steps=12, seed=42, ignition=(32, 32)):
    state = initial_state(*env.wind_speed_m_s.shape, ignition)
    rng = np.random.default_rng(seed)
    history = [state.copy()]
    for _ in range(steps):
        state = spread_step(state, env, rng)
        history.append(state.copy())
    return history
