import numpy as np

def svm_margin_width(w: np.ndarray) -> float:
    norm = np.linalg.norm(w)
    margin = 2.0/norm
    return margin 
