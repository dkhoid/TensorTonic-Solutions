import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X=np.array(X)
    
    cov=np.cov(X,rowvar=False)
    std=np.std(X,axis=0,ddof=1)
    return (cov/np.outer(std,std))