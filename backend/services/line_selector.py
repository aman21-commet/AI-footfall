import cv2
import json

line_points = []

def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:

        if len(line_points) < 2:
            line_points.append((x, y))
            print(f"Point Selected: ({x}, {y})")

cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

cv2.namedWindow("Footfall Line Selector")
cv2.setMouseCallback("Footfall Line Selector", mouse_callback)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    for point in line_points:
        cv2.circle(frame, point, 6, (0, 255, 0), -1)

    if len(line_points) == 2:
        cv2.line(
            frame,
            line_points[0],
            line_points[1],
            (0, 255, 0),
            3
        )

    cv2.putText(
        frame,
        "Select 2 points for Footfall Line",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        "S=Save | R=Reset | Q=Quit",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow("Footfall Line Selector", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("r"):
        line_points.clear()
        print("Reset")

    elif key == ord("s"):

        if len(line_points) == 2:

            data = {
                "footfall_line": line_points
            }

            with open("config/lines.json", "w") as f:
                json.dump(data, f, indent=4)

            print("Line Saved")

    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()