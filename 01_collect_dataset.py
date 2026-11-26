"""Collect labelled landmark samples. Press F/P/V/I to save one sample."""
import csv, os
import cv2
from features import extract_features
from vision_utils import create_hand_landmarker, detect_hands
from config import HAND_MODEL_PATH

OUT = "gestures.csv"
KEY_TO_LABEL = {ord("f"): "fist", ord("p"): "palm", ord("v"): "peace", ord("i"): "point"}

if not os.path.isfile(HAND_MODEL_PATH):
    raise SystemExit(f"Missing {HAND_MODEL_PATH}. Download hand_landmarker.task into models/.")
detector = create_hand_landmarker(HAND_MODEL_PATH)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    detector.close()
    raise SystemExit("Webcam unavailable. Close other camera apps and retry.")

counts = {label: 0 for label in KEY_TO_LABEL.values()}
if os.path.isfile(OUT):
    with open(OUT, newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            if row:
                counts[row[-1]] = counts.get(row[-1], 0) + 1

ts = 0
print("F=fist, P=palm, V=peace, I=point, Q=quit. Each keypress saves one frame.")
try:
    while True:
        ok, frame = cap.read()
        if not ok: break
        frame = cv2.flip(frame, 1)
        h,w = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        ts += 33
        result = detect_hands(detector, rgb, ts)
        hand = result.hand_landmarks[0] if result.hand_landmarks else None
        if hand:
            for lm in hand:
                cv2.circle(frame, (int(lm.x*w), int(lm.y*h)), 3, (0,255,0), -1)
            cv2.circle(frame, (int(hand[8].x*w), int(hand[8].y*h)), 8, (0,0,255), -1)
            cv2.putText(frame, "Hand detected - press gesture key to save", (10,30), cv2.FONT_HERSHEY_SIMPLEX, .6, (0,255,0), 2)
        else:
            cv2.putText(frame, "Show one hand to camera", (10,30), cv2.FONT_HERSHEY_SIMPLEX, .7, (0,0,255), 2)
        y = 65
        for label in ("fist","palm","peace","point"):
            cv2.putText(frame, f"{label}: {counts.get(label,0)}", (10,y), cv2.FONT_HERSHEY_SIMPLEX, .55, (255,255,255), 1)
            y += 25
        cv2.imshow("Air Invaders Dataset Collector", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"): break
        if key in KEY_TO_LABEL and hand:
            feats = extract_features(hand)
            if feats is not None:
                with open(OUT, "a", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow(list(feats) + [KEY_TO_LABEL[key]])
                counts[KEY_TO_LABEL[key]] += 1
                print(f"Saved {KEY_TO_LABEL[key]} sample: {counts[KEY_TO_LABEL[key]]}")
finally:
    cap.release()
    detector.close()
    cv2.destroyAllWindows()
