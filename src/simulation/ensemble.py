"""Monte Carlo wrapper for scenario variability, not calibrated probabilities."""
import numpy as np
from src.simulation.spread_prototype import simulate

def monte_carlo_ensemble(env_factory, runs=30, steps=12, seed=100):
    if runs < 2:
        raise ValueError("Use at least two runs for an ensemble")
    final_states = []
    for i in range(runs):
        env = env_factory(seed + i)
        history = simulate(env, steps=steps, seed=seed + i)
        final_states.append(history[-1])
    stack = np.stack(final_states, axis=0)
    # Fraction of runs in which each cell burned by the final step.
    burned_fraction = np.mean((stack == 1) | (stack == 2), axis=0)
    return {
        "final_states": stack,
        "burned_fraction": burned_fraction,
        "runs": runs,
        "steps": steps,
    }
