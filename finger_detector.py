"""Decides whether each finger is open or closed, using the 21 hand points."""
from math import dist  # distance between two points

# finger name: (fingertip number, middle joint number)
FINGERS = {
    "Index": (8, 6),
    "Middle": (12, 10),
    "Ring": (16, 14),
    "Little": (20, 18),
}

# Bigger number = the thumb must stick out further to count as open.
THUMB_LIMIT = 0.7


def get_finger_states(points):
    """Return a dictionary such as {"Thumb": True, "Index": False, ...}.
    True means open."""
    wrist = points[0]

    # Thumb: it moves sideways, so check how far its tip (4) is from the
    # base of the index finger (5), compared with the width of the palm.
    palm_width = dist(points[5], points[17])
    states = {"Thumb": dist(points[4], points[5]) > THUMB_LIMIT * palm_width}

    # Other fingers: an open fingertip is farther from the wrist than
    # its middle joint. A folded fingertip comes back towards the wrist.
    for name, (tip, joint) in FINGERS.items():
        states[name] = dist(points[tip], wrist) > dist(points[joint], wrist)

    return states
from math import dist

FINGERS = {"Index": (8, 6), "Middle": (12, 10), "Ring": (16, 14), "Little": (20, 18)}
THUMB_LIMIT = 0.7


def get_finger_states(points):
    """Return which fingers are open (True) or closed (False)."""
    wrist = points[0]
    palm_width = dist(points[5], points[17])
    states = {"Thumb": dist(points[4], points[5]) > THUMB_LIMIT * palm_width}
    for name, (tip, joint) in FINGERS.items():
        states[name] = dist(points[tip], wrist) > dist(points[joint], wrist)
    return states