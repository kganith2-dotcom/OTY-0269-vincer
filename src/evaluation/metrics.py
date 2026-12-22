"""Transparent metrics with explicit units."""
import numpy as np
from src.simulation.states import BURNING, BURNED

def burned_area_hectares(state, cell_size_m=100):
    burned_cells = int(np.count_nonzero((state == BURNED) | (state == BURNING)))
    return burned_cells * (cell_size_m ** 2) / 10_000

def state_counts(state):
    return {
        "burning_cells": int(np.count_nonzero(state == BURNING)),
        "burned_cells": int(np.count_nonzero(state == BURNED)),
        "burning_or_burned_cells": int(np.count_nonzero(
            (state == BURNING) | (state == BURNED)
        )),
    }
