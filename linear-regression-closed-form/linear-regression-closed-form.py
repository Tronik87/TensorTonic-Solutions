import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    # Write code here
    x= np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    x_transpose= x.T
    y_transpose = y.T

    p1 = np.linalg.inv(x_transpose@x)
    w = p1@(x_transpose@y)

    return w