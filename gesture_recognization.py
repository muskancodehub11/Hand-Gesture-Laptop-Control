"""Turns the 21 hand points and the finger states into a gesture name."""
from math import dist

PINCH_LIMIT = 0.35   # thumb and index tips closer than this = pinch
SPREAD_LIMIT = 0.55  # index and middle tips farther apart than this = peace sign

# Order: (Thumb, Index, Middle, Ring, Little)
# True = open, False = closed, None = does not matter
# To add your own gesture, add one line here.
GESTURES = {
    "Open Palm": (None, True, True, True, True),
    "Fist": (False, False, False, False, False),
    "One Finger": (None, True, False, False, False),
    "Two Fingers": (None, True, True, False, False),
    "Thumbs Up": (True, False, False, False, False),
    "Rock": (None, True, False, False, True),
}


def recognize_gesture(points, states):
    """Return the name of the gesture, or "Unknown"."""
    # Distances are compared with the palm width, so that it works
    # whether your hand is near the camera or far from it.
    palm_width = dist(points[5], points[17])
    wrist = points[0]

    # Pinch is checked first. The second condition stops a fist
    # (index tip curled into the palm) from counting as a pinch.
    tips_touch = dist(points[4], points[8]) < PINCH_LIMIT * palm_width
    index_reaching = dist(points[8], wrist) > dist(points[5], wrist)
    if tips_touch and index_reaching:
        return "Pinch"

    fingers = list(states.values())
    for name, pattern in GESTURES.items():
        if all(want is None or want == got for want, got in zip(pattern, fingers)):
            # Two fingers apart make a V, which is the peace sign.
            if name == "Two Fingers":
                if dist(points[8], points[12]) > SPREAD_LIMIT * palm_width:
                    return "Peace Sign"
            return name

    return "Unknown"