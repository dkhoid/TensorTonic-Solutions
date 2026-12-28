import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    arr = np.ones((len(A[0]),len(A)))
    print(arr)
    for i in range(len(A)):
        for j in range(len(A[0])):
            arr[j][i] = A[i][j]
    return arr
    pass
