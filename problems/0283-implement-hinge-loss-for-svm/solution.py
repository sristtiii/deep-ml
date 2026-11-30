import numpy as np

def hinge_loss(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    total =0
    for i in range(len(y_pred)):
        val = y_true[i]*y_pred[i]
        val =1-val
        total+= np.maximum(0,val)
    return total/(len(y_pred))