import numpy as np

def calculate_portfolio_variance(cov_matrix: list[list[float]], weights: list[float]) -> float:
    weights = np.asarray(weights,dtype=float)
    cov_matrix = np.asarray(cov_matrix,dtype=float)
    return float(weights.T @ cov_matrix @ weights)