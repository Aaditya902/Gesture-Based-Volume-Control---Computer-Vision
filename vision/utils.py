import math
from config import MIN_DISTANCE, MAX_DISTANCE

def calculate_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def map_to_volume(distance):
    volume = (distance - MIN_DISTANCE) / (MAX_DISTANCE - MIN_DISTANCE)
    return max(0.0, min(volume, 1.0))