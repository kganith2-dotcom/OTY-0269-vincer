import numpy as np
import pytest
from src.data_engine.grid_contract import GridSpec, validate_layer
from src.simulation.environment import make_synthetic_demo_environment
from src.simulation.spread_prototype import initial_state, simulate
from src.evaluation.metrics import burned_area_hectares

def test_ps1_grid_contract():
    spec = GridSpec()
    assert (spec.rows, spec.cols, spec.cell_size_m, spec.step_minutes) == (64,64,100,10)
    assert spec.cell_area_hectares == 1.0

def test_layer_shape_and_finite_values():
    spec = GridSpec()
    assert validate_layer("x", np.zeros((64,64)), spec).shape == (64,64)
    with pytest.raises(ValueError):
        validate_layer("bad", np.zeros((10,10)), spec)
    bad = np.zeros((64,64)); bad[0,0] = np.nan
    with pytest.raises(ValueError):
        validate_layer("nan", bad, spec)

def test_demo_environment_ranges():
    env = make_synthetic_demo_environment()
    env.validate()
    assert env.wind_speed_m_s.min() >= 0
    assert env.moisture_fraction.min() >= 0
    assert env.moisture_fraction.max() <= 1

def test_simulation_reproducible_with_same_seed():
    env = make_synthetic_demo_environment(seed=5)
    h1 = simulate(env, steps=4, seed=10)
    h2 = simulate(env, steps=4, seed=10)
    assert all(np.array_equal(a,b) for a,b in zip(h1,h2))

def test_initial_ignition_and_area_units():
    state = initial_state()
    assert np.count_nonzero(state == 1) == 1
    assert burned_area_hectares(state) == 1.0
