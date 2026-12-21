import numpy as np

def convert_range(values: np.ndarray, c: float, d: float) -> np.ndarray:
    minn = np.min(values)
    maxx = np.max(values)
    return c + ((d - c) / (maxx - minn)) * (values - minn)