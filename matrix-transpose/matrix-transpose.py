import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    a=np.asarray(A, dtype=np.int32)
    rows=a.shape[0]
    cols=a.shape[1]

    arr=np.zeros((cols , rows), dtype=a.dtype)

    for i in range(cols):
        for j in range(rows):
            arr[i][j]=a[j][i]

    return arr