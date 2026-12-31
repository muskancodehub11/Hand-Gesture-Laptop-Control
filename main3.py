"""Stage 4: virtual mouse. Press M to turn the mouse on or off, Q to quit."""
import cv2
import pyautogui

from finger_detector import get_finger_states
from gesture_recognizer import recognize_gesture
from hand_tracker import HandTracker
from mouse_controller import MARGIN, MouseController

WINDOW = "Hand Gesture Control - Stage 4"


def write(frame, text, row, colour):
    cv2.putText(frame, text, (10, row), cv2.FONT_HERSHEY_SIMPLEX, 0.8, colour, 2)


def main():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        print("Could not open the webcam. Close other camera apps and try again.")
        return

    tracker = HandTracker()
    mouse = MouseController()
    mouse_on = False  # start OFF, for safety
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("The webcam stopped sending pictures.")
                break

            frame = cv2.flip(frame, 1)
            height, width = frame.shape[:2]
            points = tracker.find_hand(frame)
            gesture, action = "No hand", "-"

            if points:
                gesture = recognize_gesture(points, get_finger_states(points))
                if mouse_on:
                    action = mouse.update(gesture, points, width, height)
            else:
                mouse.reset()

            # Move your index finger inside this box to reach the whole screen.
            cv2.rectangle(frame, (MARGIN, MARGIN),
                          (width - MARGIN, height - MARGIN), (255, 0, 255), 2)
            write(frame, f"Mouse: {'ON' if mouse_on else 'OFF (press M)'}", 30,
                  (0, 255, 0) if mouse_on else (0, 0, 255))
            write(frame, f"Gesture: {gesture}", 60, (0, 255, 255))
            write(frame, f"Action: {action}", 90, (255, 255, 0))
            cv2.imshow(WINDOW, frame)
            cv2.setWindowProperty(WINDOW, cv2.WND_PROP_TOPMOST, 1)  # stay on top

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
            if key == ord("m"):
                mouse_on = not mouse_on
                mouse.reset()
            if cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                break
    except pyautogui.FailSafeException:
        print("Emergency stop: the mouse was moved to a screen corner.")
    finally:
        camera.release()
        tracker.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()