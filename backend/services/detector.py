from ultralytics import YOLO

model = YOLO("models/yolo/yolov8n.pt")

def detect(frame):
    results = model(frame)

    persons = []

    for result in results:
        for box in result.boxes:
            cls = int(box.cls[0])

            if cls == 0:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                persons.append((x1, y1, x2, y2))

    return persons