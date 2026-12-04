from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    res={}
    x=np.asarray(x , dtype=float)
    mean = np.mean(x)
    median = np.median(x)
    counts = Counter(x.tolist())
    highest= max(counts.values())

    mode = min (value for value , count in counts.items() if count == highest)

    res['mean']= mean
    res['median'] = median
    res['mode'] = mode
    return res