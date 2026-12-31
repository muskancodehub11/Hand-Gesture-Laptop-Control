# Hand Gesture Laptop Control

Control your laptop cursor, click, and scroll using only a standard webcam — no extra hardware or model training required.

Uses **MediaPipe Hands** to track 21 real-time hand landmarks, applies palm-width-normalized geometric rules to classify gestures, and translates stable gestures into mouse actions via **PyAutoGUI**. Built across progressive stages so each layer can be tested independently.

---

## Features

- Single-webcam, real-time 21-landmark hand tracking via MediaPipe Hands
- Scale-invariant finger open/closed detection normalized by palm width
- Rule-based gesture classification (no dataset or training required)
- Virtual mouse actions: cursor movement, left click (pinch), and vertical scrolling
- Gesture stabilization (requires holding a gesture across frames) and cursor smoothing to suppress jitter
- Built-in safety: mouse control starts **OFF**, `M` toggles it on/off, and PyAutoGUI's corner fail-safe aborts immediately

---

## Gesture Reference

| Gesture | Hand Pose | Mouse Action |
| --- | --- | --- |
| **One Finger** | Index finger open only | Move cursor |
| **Pinch** | Thumb and index tips touching | Left click |
| **Two Fingers / Peace** | Index and middle fingers open | Scroll up / down |
| **Fist** | All fingers closed | Pause (idle) |
| **Open Palm** | All fingers open | Pause (idle) |
| **Thumbs Up** | Thumb open only | Pause (idle) |
| **Rock** | Index and little fingers open | Pause (idle) |

---

## Technologies

- **Python 3.12** (tested environment)
- **MediaPipe** (`0.10.21`) — 21-point hand landmark detection
- **OpenCV** (`opencv-contrib-python==4.11.0.86`) — webcam capture and visual overlay
- **PyAutoGUI** (`0.9.54`) — cross-platform mouse control
- **NumPy** (`1.26.4`) — numerical computation

---

## Architecture

```text
Webcam Frame (cv2.VideoCapture, mirrored)
   │
   ▼
hand_tracker.py       ──► MediaPipe Hands (21 pixel-space landmarks)
   │
   ▼
finger_detector.py    ──► Open/closed state for all 5 fingers (palm-normalized)
   │
   ▼
gesture_recognizer.py ──► Gesture label + geometric pinch/distance checks
   │
   ▼
mouse_controller.py   ──► Margin mapping, smoothing, stability check, PyAutoGUI action
```

---

## Folder Structure

```text
Hand-Gesture-Laptop-Control/
├── main.py                   # Stage 2 – hand tracking & finger open/closed display
├── main2.py                  # Stage 3 – hand tracking & gesture label recognition
├── main3.py                  # Stage 4 – full virtual mouse control (recommended)
├── hand_tracker.py           # MediaPipe Hands wrapper (21 landmark points)
├── finger_detector.py        # Determines open/closed state for each finger
├── gesture_recognizer.py     # Active gesture classifier module
├── gesture_recognization.py  # Earlier gesture classifier draft (kept for reference)
├── mouse_controller.py       # Cursor mapping, smoothing, click/scroll actions
├── check_env.py              # Empty placeholder file (0 KB)
├── requirements.txt          # Pinned runtime dependencies
└── .gitignore
```

---

## Installation

```bash
git clone https://github.com/muskancodehub11/Hand-Gesture-Laptop-Control.git
cd Hand-Gesture-Laptop-Control

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

> On Linux, PyAutoGUI may also require system packages such as `python3-tk` and `scrot`.

---

## Execution Commands

```bash
# Stage 2 – verify hand landmark and finger state detection
python main.py

# Stage 3 – verify gesture recognition overlay
python main2.py

# Stage 4 – launch full virtual mouse control (recommended)
python main3.py
```

### Runtime Controls

| Key | Action |
| --- | --- |
| `M` | Toggle virtual mouse **ON / OFF** (starts **OFF** for safety) |
| `Q` or `Esc` | Quit |
| Screen corner | PyAutoGUI emergency fail-safe abort |

---

## Workflow

1. Flip webcam frame horizontally for intuitive mirror movement.
2. Detect 21 hand landmarks using `HandTracker`.
3. Evaluate each finger's open/closed state relative to wrist and palm-width scale.
4. Classify the current frame's gesture with pinch distance thresholds.
5. If mouse mode is enabled (`M`), require gesture stability and map index tip inside the magenta active box onto full screen coordinates with smoothing.

---

## Actual Results

This project uses deterministic, rule-based geometric classification rather than a trained supervised model, so no accuracy or F1 benchmark dataset is included. No FPS or latency benchmarks are committed to the repository.

- All four pipeline modules and three runnable stage entry points (`main.py`, `main2.py`, `main3.py`) are verified syntactically.
- Real-time execution requires a physical webcam and desktop display environment.

---

## Limitations

- Single-hand tracking focused; no multi-hand gesture combinations.
- Sensitivity depends on lighting conditions, background clutter, and webcam frame rate.
- Thresholds (`SMOOTHING`, `STABLE_FRAMES`, `CLICK_COOLDOWN`, `MARGIN`, `PINCH_LIMIT`) are hard-coded constants and may need tuning per user/monitor.
- `gesture_recognization.py` is an earlier legacy copy kept for reference, and `check_env.py` is currently empty.

---

## Future Improvements

- Add drag-and-drop, right-click, and media/volume control gestures.
- Move tuning constants into a JSON/YAML config file or simple calibration UI.
- Add unit tests for `finger_detector.py` and `gesture_recognizer.py` using synthetic landmark coordinates.
- Implement a real environment check inside `check_env.py` (verifying camera index, MediaPipe, and PyAutoGUI imports).

---

## Author

**Muskan Pal** — [@muskancodehub11](https://github.com/muskancodehub11)
