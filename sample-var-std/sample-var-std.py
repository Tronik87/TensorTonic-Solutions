import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x=np.asarray(x , dtype=float)
    n=len(x)
    deviation =np.sum((x-np.mean(x))**2)
    var = deviation/(n-1)
    std= (var)**(0.5)
    return {"variance": var, "standard_deviation":std}