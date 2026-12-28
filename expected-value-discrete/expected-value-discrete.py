import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    ans=0
    for a,b in zip(x,p):
        ans+=a*b
    return ans
    pass