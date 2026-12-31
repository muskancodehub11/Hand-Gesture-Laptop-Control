# Hand Gesture Laptop Control

Control your laptop with hand gestures using only a webcam — no extra hardware required.

This project uses **MediaPipe Hands** to detect 21 hand landmarks in real time, classifies the
shape of the hand into a gesture, and maps that gesture to a mouse action (move, click, scroll)
through **PyAutoGUI**. It is built as a set of four progressive stages, so each stage adds one
capability on top of the previous one.

---

## Overview

The pipeline runs in four steps on every webcam frame:

1. **Detect the hand** — MediaPipe returns 21 landmark points (`hand_tracker.py`).
2. **Read the fingers** — each of the five fingers is marked open or closed (`finger_detector.py`).
3. **Recognise the gesture** — the finger pattern and geometric distances identify the gesture (`gesture_recognizer.py`).
4. **Act** — the gesture is translated into a mouse movement, click or scroll (`mouse_controller.py`).

All distance checks are normalised by the palm width, so recognition keeps working whether your
hand is close to the camera or far from it.

---

## Features

- Real-time hand tracking with a single webcam (no depth camera or gloves).
- Finger open/closed detection for thumb, index, middle, ring and little finger.
- Rule-based gesture recognition — no model training required.
- Scale-invariant recognition (works at different distances from the camera).
- Virtual mouse control: cursor movement, left click and scrolling.
- Gesture stabilisation: a gesture must be held for a few frames before it triggers, which
  removes accidental actions.
- Cursor smoothing to reduce hand shake.
- Safety controls: the mouse starts **off**, `M` toggles it, and PyAutoGUI's fail-safe lets you
  abort by moving the pointer to a screen corner.

---

## Gesture Reference

| Gesture | Fingers | Mouse action |
|---|---|---|
| One Finger | Index only | Move the cursor |
| Pinch | Thumb and index tips touching | Left click |
| Two Fingers / Peace Sign | Index and middle | Scroll up / down |
| Fist | All closed | Pause (no action) |
| Open Palm | All open | Pause (no action) |
| Thumbs Up | Thumb only | Pause (no action) |
| Rock | Index and little | Pause (no action) |

Any gesture that is not mapped to an action leaves the mouse idle, so the cursor never moves by
accident.

---

## Technologies

- **Python 3.12**
- **OpenCV** (`opencv-contrib-python`) — webcam capture and on-screen overlay
- **MediaPipe** — hand landmark detection
- **PyAutoGUI** — mouse and keyboard control
- **NumPy** — numerical support for the above libraries

---

## Project Structure

```
hand-gesture-laptop-control/
├── main.py                  # Stage 2 – track the hand and show finger open/closed states
├── main2.py                 # Stage 3 – track the hand and display the recognised gesture
├── main3.py                 # Stage 4 – full virtual mouse (recommended entry point)
├── hand_tracker.py          # MediaPipe wrapper: returns the 21 hand landmark points
├── finger_detector.py       # Decides whether each finger is open or closed
├── gesture_recognizer.py    # Maps landmark points + finger states to a gesture name
├── gesture_recognization.py # Earlier copy of the gesture recogniser (kept for reference)
├── mouse_controller.py      # Turns gestures into cursor movement, clicks and scrolling
├── check_env.py             # Placeholder environment check script (empty)
├── requirements.txt
└── .gitignore
```

---

## Installation

### Prerequisites

- Python 3.12
- A working webcam
- Windows, macOS or Linux (PyAutoGUI and MediaPipe are cross-platform)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/muskancodehub11/hand-gesture-laptop-control.git
cd hand-gesture-laptop-control

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 3. Install the dependencies
pip install -r requirements.txt
```

---

## Execution

Run the stage you need from the project directory:

```bash
# Stage 2 – verify the hand and finger detection
python main.py

# Stage 3 – verify the gesture recognition
python main2.py

# Stage 4 – the full virtual mouse (recommended)
python main3.py
```

### Controls

| Key | Action |
|---|---|
| `M` | Turn the virtual mouse on / off (starts off for safety) |
| `Q` or `Esc` | Quit |
| Window close button | Quit |

To reach the whole screen, move your index finger inside the magenta box drawn on the video
window. Move the pointer to a screen corner at any time for an emergency stop.

---

## How It Works

- **Hand tracking** — MediaPipe's `Hands` solution returns 21 normalised landmarks per frame,
  which are converted to pixel coordinates (`hand_tracker.py`).
- **Finger states** — a non-thumb finger is "open" when its fingertip is farther from the wrist
  than its middle joint; the thumb is "open" when its tip is far enough from the index base
  relative to the palm width (`finger_detector.py`).
- **Gesture recognition** — the finger states are matched against a table of gesture patterns,
  with extra geometric checks for pinch and peace sign (`gesture_recognizer.py`).
- **Mouse control** — the index fingertip is mapped onto the screen with a margin, smoothed over
  successive frames, and the gesture triggers the matching PyAutoGUI action (`mouse_controller.py`).

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `Could not open the webcam` | Close other apps using the camera and make sure it is not disabled. |
| Gestures feel slow or jumpy | Adjust `SMOOTHING`, `STABLE_FRAMES` and `CLICK_COOLDOWN` in `mouse_controller.py`. |
| Cursor does not reach the screen edges | Reduce `MARGIN` in `mouse_controller.py`. |
| Pinch triggers too easily / not at all | Tune `PINCH_LIMIT` in `gesture_recognizer.py`. |
| On Linux, PyAutoGUI errors | Install the system packages PyAutoGUI needs (`python3-tk`, `scrot`). |

---

## License

Released under the MIT License. © 2026 Km Muskan Pal.

---

## Author

**Km Muskan Pal**
GitHub: [@muskancodehub11](https://github.com/muskancodehub11)
