from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    
    mean=0
    median=0
    
    mean=sum(x)/len(x)
    x=sorted(x)
    cnt = Counter(x)
    mode=cnt.most_common(1)[0][0]
    if(len(x)%2):
        median=x[len(x)//2]
    else:
        median = 1.0*(x[len(x)//2]+x[len(x)//2-1])/2
    
    ans = {
        "mean":mean,
        "median":median,
        "mode":mode
    }
    print(ans)
    return ans
    pass