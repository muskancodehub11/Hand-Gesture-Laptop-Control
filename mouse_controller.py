"""Turns gestures into mouse movement, clicks and scrolling."""
import time

import pyautogui

pyautogui.PAUSE = 0  # no delay after each mouse command, so no lag

# Settings you can change
MARGIN = 100           # border of the camera picture that is not used (pixels)
SMOOTHING = 5          # bigger = steadier cursor, but slower
CLICK_COOLDOWN = 0.5   # seconds to wait before another click
SCROLL_SPEED = 5       # bigger = faster scrolling
STABLE_FRAMES = 3      # a gesture must last this many pictures to count
EDGE = 5               # keep the cursor this far from the screen edges


class MouseController:
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()
        self.last_click = 0
        self.reset()

    def reset(self):
        """Forget the previous gesture (used when the hand disappears)."""
        self.gesture = None
        self.count = 0
        self.scroll_y = None

    def update(self, gesture, points, width, height):
        """Act on the gesture. Return a short message for the screen."""
        # Peace Sign and Two Fingers both mean "scroll".
        if gesture == "Peace Sign":
            gesture = "Two Fingers"

        if gesture == self.gesture:
            self.count += 1
        else:
            self.gesture, self.count = gesture, 1
            self.scroll_y = None

        if self.count < STABLE_FRAMES:
            return "Waiting"

        x, y = points[8]  # index fingertip

        if gesture == "One Finger":
            self.move(x, y, width, height)
            return "Moving"

        if gesture == "Pinch":
            # "==" means: click only once, when the pinch begins.
            if (self.count == STABLE_FRAMES
                    and time.time() - self.last_click > CLICK_COOLDOWN):
                pyautogui.click()
                self.last_click = time.time()
            return "Click"

        if gesture == "Two Fingers":
            if self.scroll_y is not None:
                amount = (self.scroll_y - y) * SCROLL_SPEED  # hand up = scroll up
                if amount:
                    pyautogui.scroll(amount)
            self.scroll_y = y
            return "Scrolling"

        return "Paused"  # fist and all other gestures

    def move(self, x, y, width, height):
        # Stretch the box inside the camera picture to the whole screen.
        ratio_x = (x - MARGIN) / (width - 2 * MARGIN)
        ratio_y = (y - MARGIN) / (height - 2 * MARGIN)
        target_x = min(max(ratio_x * self.screen_width, EDGE), self.screen_width - EDGE)
        target_y = min(max(ratio_y * self.screen_height, EDGE), self.screen_height - EDGE)

        # Go only part of the way each time. This removes shaking.
        now_x, now_y = pyautogui.position()
        pyautogui.moveTo(now_x + (target_x - now_x) / SMOOTHING,
                         now_y + (target_y - now_y) / SMOOTHING)