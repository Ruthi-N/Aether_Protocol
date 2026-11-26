# ⚡ AETHER Protocol
### A Gesture-Controlled Arcade Game Powered by Computer Vision and Machine Learning

AETHER Protocol is an interactive, real-time gesture-controlled arcade game that allows players to control gameplay using hand gestures instead of a traditional keyboard or mouse.

Built using **Python, OpenCV, MediaPipe and Machine Learning**, the project transforms webcam input into meaningful hand gestures and translates them into in-game actions.

The project combines computer vision, landmark detection, feature extraction and a Random Forest classifier to create an interactive gaming experience.

---

## 🎮 Project Highlights

- Real-time hand tracking using MediaPipe.
- Detection of 21 hand landmarks.
- Numerical feature extraction and normalisation.
- Custom gesture classification using Random Forest.
- Webcam-based, touch-free game controls.
- Interactive arcade gameplay with enemies, levels and boss battles.
- Score tracking and competition leaderboard.
- Local result storage as a fallback when online submission is unavailable.

## ✋ Gesture Controls

| Hand Gesture | Game Action |
|---|---|
| ☝️ Point | Steer and auto-fire |
| ✊ Fist | Activate rapid-fire boost |
| ✋ Open Palm | Activate temporary shield |
| ✌️ Peace | Trigger special attack / chain lightning |

## 🧠 How It Works

AETHER follows a computer vision and machine learning pipeline:

1. **Webcam Input:** Captures live video frames using OpenCV.
2. **Hand Detection:** MediaPipe detects the hand and extracts 21 landmarks.
3. **Feature Extraction:** The landmark coordinates are converted into numerical features.
4. **Model Prediction:** A trained Random Forest classifier predicts the hand gesture.
5. **Game Interaction:** The predicted gesture is mapped to the corresponding game action.
6. **Score Submission:** Game results are stored locally or submitted to the online leaderboard.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand detection and landmark extraction |
| NumPy | Numerical operations |
| Pandas | Dataset handling |
| Scikit-learn | Random Forest classification |
| Joblib | Saving and loading the trained model |
| Pygame | Game development and rendering |

---

## 📁 Project Structure

```text
AETHER_PROTOCOL_WORKSHOP/
│
├── models/
│   └── hand_landmarker.task
│
├── config.py
├── features.py
├── vision_utils.py
│
├── 01_collect_dataset.py
├── 02_normalisation_demo.py
├── 03_train_gesture_model.py
├── 04_test_live_gestures.py
│
├── air_invaders_aether_competition.py
│
├── requirements.txt
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `config.py` | Contains configuration and gesture-related settings. |
| `features.py` | Converts hand landmarks into numerical features. |
| `vision_utils.py` | Contains utilities for MediaPipe hand detection. |
| `01_collect_dataset.py` | Collects hand gesture samples to build the dataset. |
| `02_normalisation_demo.py` | Demonstrates landmark normalisation. |
| `03_train_gesture_model.py` | Trains the Random Forest gesture classifier. |
| `04_test_live_gestures.py` | Tests gesture predictions using the webcam. |
| `air_invaders_aether_competition.py` | Runs the main AETHER arcade game. |

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Visual Studio Code
- A working webcam
- Windows is the primary setup environment for these instructions.

### 1. Clone the Repository

```bash
git clone https://github.com/Ruthi-N/Aether_Protocol.git
```

Navigate into the project directory:

```bash
cd Aether_Protocol
```

### 2. Create a Virtual Environment

```bash
py -3.12 -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

### 5. Verify the Model Asset

The MediaPipe Hand Landmarker model must be available at:

```text
models/hand_landmarker.task
```

Check its presence in PowerShell:

```powershell
Test-Path .\models\hand_landmarker.task
```

The expected output is:

```text
True
```

---

## ▶️ Running the Project

Run the scripts in the following order.

**Step 1 — Collect Gesture Dataset**

```bash
python 01_collect_dataset.py
```

Collect samples for the supported hand gestures. This generates `gestures.csv`.

**Step 2 — Understand Landmark Normalisation**

```bash
python 02_normalisation_demo.py
```

Visualise how hand landmark coordinates are normalised. This is a demonstration script and does not modify the dataset.

**Step 3 — Train the Gesture Recognition Model**

```bash
python 03_train_gesture_model.py
```

Train the Random Forest classifier using the collected dataset. This generates `gesture_model.pkl`.

**Step 4 — Test Live Gesture Recognition**

```bash
python 04_test_live_gestures.py
```

Open the webcam and test whether the trained model correctly recognises hand gestures.

**Step 5 — Launch AETHER Protocol**

```bash
python air_invaders_aether_competition.py
```

Start the game and control it using your hand gestures!

> Run each command separately and verify its output before moving to the next step.

---

## 📊 Generated Files

The following files are generated during execution:

| File | Purpose |
|---|---|
| `gestures.csv` | Collected gesture dataset |
| `gesture_model.pkl` | Trained gesture classification model |
| `aether_results.csv` | Local game results fallback |

These files are generated locally and are not required to be committed to the repository.

---

## 🏆 Competition and Leaderboard

AETHER includes a competition mode with player registration and score submission.

- Completed game results can be submitted to the configured online leaderboard.
- Local CSV storage is used as a fallback when online submission is unavailable.
- Leaderboard ranking prioritises wins, fewer misses, shorter completion time and higher score.

An internet connection is required for online score submission.

---

## 🔧 Troubleshooting

**1. Webcam is not opening**
- Ensure the webcam is connected and accessible.
- Close other applications currently using the camera.
- Check camera permissions.

**2. MediaPipe model file is missing**
- Verify that `hand_landmarker.task` exists inside the `models` directory.
- Ensure the folder structure is correct.

**3. Gesture model is missing**
- Run `01_collect_dataset.py` and then `03_train_gesture_model.py`.
- Ensure `gesture_model.pkl` is generated before running the live test or game.

**4. Module not found errors**
- Activate the `.venv` environment.
- Run `python -m pip install -r requirements.txt`.

**5. Gestures are not recognised accurately**
- Ensure sufficient lighting.
- Keep the hand visible within the camera frame.
- Collect diverse gesture samples with different hand positions, distances and orientations.
- Test the model using `04_test_live_gestures.py` before launching the game.

---

## 🚀 Future Improvements

- Improve gesture classification accuracy and robustness.
- Expand the gesture vocabulary.
- Improve recognition under varying lighting and camera conditions.
- Add more game levels and interactive features.
- Explore alternative machine learning models.
- Improve real-time prediction stability.

---

## 👩‍💻 Built With

**AETHER Protocol** — Exploring the intersection of Computer Vision, Machine Learning and interactive gaming.

*Control the game. Don't touch the controls.*

