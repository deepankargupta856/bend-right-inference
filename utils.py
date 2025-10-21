import numpy as np
from typing import List

def calculate_angle(a: List[float], b: List[float], c: List[float]) -> float:
    """
    Calculates the angle between three points in a 2D plane.
    Points are assumed to be in [x, y] format.
    """
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)
    
    # Calculate vectors
    ba = a - b
    bc = c - b
    
    # Calculate angle
    cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
    angle = np.arccos(np.clip(cosine_angle, -1.0, 1.0)) # Use clip for stability
    
    return np.degrees(angle)

