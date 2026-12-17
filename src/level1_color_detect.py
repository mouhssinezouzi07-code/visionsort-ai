"""Level 1: detect red / green / blue objects with the webcam (OpenCV, HSV)."""
import cv2
import numpy as np

RANGES = {
    "red":   [(np.array([0, 120, 70]), np.array([10, 255, 255])),
              (np.array([170, 120, 70]), np.array([180, 255, 255]))],
    "green": [(np.array([40, 70, 70]), np.array([85, 255, 255]))],
    "blue":  [(np.array([90, 80, 70]), np.array([130, 255, 255]))],
}

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit("No camera found. Plug in / allow camera access.")
    print("Show a red, green or blue object. Press q to quit.")
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        for name, ranges in RANGES.items():
            mask = None
            for lo, hi in ranges:
                m = cv2.inRange(hsv, lo, hi)
                mask = m if mask is None else cv2.bitwise_or(mask, m)
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for c in contours:
                if cv2.contourArea(c) < 1500:
                    continue
                x, y, w, h = cv2.boundingRect(c)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, name, (x, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("VisionSort AI - Level 1", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
