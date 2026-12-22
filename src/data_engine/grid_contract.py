"""Grid geometry and input validation contracts."""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class GridSpec:
    rows: int = 64
    cols: int = 64
    cell_size_m: int = 100
    step_minutes: int = 10

    @property
    def cell_area_m2(self):
        return self.cell_size_m ** 2

    @property
    def cell_area_hectares(self):
        return self.cell_area_m2 / 10_000

def validate_layer(name: str, layer: np.ndarray, spec: GridSpec) -> np.ndarray:
    arr = np.asarray(layer, dtype=float)
    expected = (spec.rows, spec.cols)
    if arr.shape != expected:
        raise ValueError(f"{name}: expected shape {expected}, got {arr.shape}")
    if not np.isfinite(arr).all():
        raise ValueError(f"{name}: contains NaN or infinite values")
    return arr
