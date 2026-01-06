from typing import List, Tuple
import numpy as np

def fed_avg(weight_updates: List[Tuple[list, int]]) -> list:
    """
    Federated averaging.
    Args:
      weight_updates: list of (weights, num_samples)
    Returns:
      aggregated_weights: list of numpy arrays
    """
    total_samples = sum(n for _, n in weight_updates)
    first_weights = weight_updates[0][0]
    agg = [np.zeros_like(w) for w in first_weights]

    for weights, num_samples in weight_updates:
        for i, w in enumerate(weights):
            agg[i] += (num_samples / total_samples) * w
    return agg
