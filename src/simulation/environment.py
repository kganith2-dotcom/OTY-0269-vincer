"""Environment container and synthetic smoke-test data."""
from dataclasses import dataclass
import numpy as np
from src.data_engine.grid_contract import GridSpec, validate_layer

@dataclass
class Environment:
    wind_direction_deg: np.ndarray
    wind_speed_m_s: np.ndarray
    slope_deg: np.ndarray
    fuel_factor: np.ndarray
    moisture_fraction: np.ndarray

    def validate(self, spec=GridSpec()):
        for name in (
            "wind_direction_deg", "wind_speed_m_s", "slope_deg",
            "fuel_factor", "moisture_fraction"
        ):
            arr = validate_layer(name, getattr(self, name), spec)
            if name == "wind_speed_m_s" and (arr < 0).any():
                raise ValueError("Wind speed cannot be negative")
            if name == "slope_deg" and ((arr < 0).any() or (arr > 90).any()):
                raise ValueError("Slope must be in [0, 90] degrees")
            if name in ("fuel_factor", "moisture_fraction") and (
                (arr < 0).any() or (arr > 1).any()
            ):
                raise ValueError(f"{name} must be in [0, 1]")
        return self

def make_synthetic_demo_environment(spec=GridSpec(), seed=42):
    """Synthetic inputs for code testing only. Never use as evidence of accuracy."""
    rng = np.random.default_rng(seed)
    shape = (spec.rows, spec.cols)
    env = Environment(
        wind_direction_deg=np.full(shape, 45.0),
        wind_speed_m_s=rng.uniform(1.0, 7.0, shape),
        slope_deg=rng.uniform(0.0, 25.0, shape),
        fuel_factor=rng.uniform(0.2, 1.0, shape),
        moisture_fraction=rng.uniform(0.1, 0.8, shape),
    )
    return env.validate(spec)
