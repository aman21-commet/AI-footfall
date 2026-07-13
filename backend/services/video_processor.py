import cv2
import json
from ultralytics import YOLO
from counter import process_track

# Load saved line
with open("config/lines.json", "r") as f:
    lines = json.load(f)

footfall_line = lines["footfall_line"]

# Load YOLO model
model = YOLO("yolov8n.pt")

# Webcam
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

while True:

    ret, frame = cap.read()

    if not ret:
        print("No frame")
        break

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        classes=[0],  # Person only
        verbose=False
    )

    footfall_count = 0

    if results[0].boxes.id is not None:

        boxes = results[0].boxes.xyxy.cpu().numpy()
        ids = results[0].boxes.id.cpu().numpy()

        for box, track_id in zip(boxes, ids):

            x1, y1, x2, y2 = map(int, box)

            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2

            footfall_count = process_track(
                int(track_id),
                center_x,
                center_y,
                footfall_line
            )

        frame = results[0].plot()

    # Draw Footfall Line
    if len(footfall_line) == 2:

        cv2.line(
            frame,
            tuple(footfall_line[0]),
            tuple(footfall_line[1]),
            (0, 255, 0),
            3
        )

        cv2.putText(
            frame,
            "FOOTFALL LINE",
            tuple(footfall_line[0]),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    # Display count
    cv2.putText(
        frame,
        f"FOOTFALL: {footfall_count}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("AI Footfall System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()