import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x_avg = sum(x)/len(x)
    var=0
    for v in x:
        var+=(v-x_avg)**2
    var/=len(x)-1
    std = np.sqrt(var)
    return {"variance":var,"standard_deviation":std}
    pass