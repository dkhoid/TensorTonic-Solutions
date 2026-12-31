import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X=np.array(X)
    x_c = X-np.mean(X,axis=0)
    return (x_c.T @ x_c)/(X.shape[0]-1)
    # Write code here
    pass