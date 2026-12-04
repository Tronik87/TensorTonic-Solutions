import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    mean = p
    var= p*(1-p)
    res= [1-p if i==0 else p for i in x]
    res= np.asarray(res)
    final ={}
    final['pmf'] = res
    final['mean']= mean
    final['variance']= var
    return final
        
        
    