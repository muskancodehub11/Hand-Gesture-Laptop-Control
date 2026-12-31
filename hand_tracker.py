"""Finds one hand in a picture and returns its 21 landmark points."""
import cv2
import mediapipe as mp


class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.drawer = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            max_num_hands=1,               # track only one hand
            min_detection_confidence=0.7,  # how sure to be when first finding a hand
            min_tracking_confidence=0.6,   # how sure to be while following it
        )

    def find_hand(self, frame):
        """Draw the hand on the frame. Return 21 (x, y) points, or None."""
        # OpenCV uses BGR colour order, but MediaPipe expects RGB.
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)

        if not result.multi_hand_landmarks:
            return None

        hand = result.multi_hand_landmarks[0]
        self.drawer.draw_landmarks(frame, hand, self.mp_hands.HAND_CONNECTIONS)

        # MediaPipe gives positions from 0 to 1, so convert them to pixels.
        height, width = frame.shape[:2]
        return [(int(p.x * width), int(p.y * height)) for p in hand.landmark]

    def close(self):
        self.hands.close()