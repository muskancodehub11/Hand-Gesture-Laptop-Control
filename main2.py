"""Stage 3: track one hand and name its gesture. Press Q or Esc to quit."""
import cv2

from finger_detector import get_finger_states
from gesture_recognizer import recognize_gesture
from hand_tracker import HandTracker

WINDOW = "Hand Gesture Control - Stage 3"


def main():
    camera = cv2.VideoCapture(0)  # 0 = default webcam
    if not camera.isOpened():
        print("Could not open the webcam. Close other camera apps and try again.")
        return

    tracker = HandTracker()
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("The webcam stopped sending pictures.")
                break

            frame = cv2.flip(frame, 1)  # mirror image, so moving feels natural
            points = tracker.find_hand(frame)

            if points:
                status, colour = "Hand detected", (0, 255, 0)  # green
                states = get_finger_states(points)
                for row, (name, is_open) in enumerate(states.items()):
                    text = f"{name}: {'OPEN' if is_open else 'CLOSED'}"
                    position = (10, 75 + row * 30)  # one line under another
                    cv2.putText(frame, text, position,
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

                gesture = recognize_gesture(points, states)
                cv2.putText(frame, f"Gesture: {gesture}", (10, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
            else:
                status, colour = "No hand", (0, 0, 255)  # red

            cv2.putText(frame, status, (10, 35), cv2.FONT_HERSHEY_SIMPLEX, 1, colour, 2)
            cv2.imshow(WINDOW, frame)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):  # 27 = Esc
                break
            if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                break  # the window's X button was clicked
    finally:
        # Always release the camera, even if something goes wrong.
        camera.release()
        tracker.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()