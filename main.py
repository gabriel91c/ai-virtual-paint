import math

import cv2
import mediapipe as mp
import numpy as np

from camera import frames


def tool(points):
    raised = [points[i].y < points[i - 2].y for i in (8, 12, 16)]
    if not raised[0]:
        return "pause"
    if all(raised):
        return "size"
    return "erase" if raised[1] else "paint"


def main():
    previous = canvas = None
    radius = 6
    circles = False
    with mp.solutions.hands.Hands(max_num_hands=1) as hands:
        for frame in frames():
            frame = cv2.flip(frame, 1)
            if canvas is None:
                canvas = np.zeros_like(frame)
            height, width = frame.shape[:2]
            result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            mode = "pause"
            if result.multi_hand_landmarks:
                points = result.multi_hand_landmarks[0].landmark
                mode = tool(points)
                tip = (int(points[8].x * width), int(points[8].y * height))
                if mode == "size":
                    thumb = (points[4].x * width, points[4].y * height)
                    radius = max(2, min(50, int(math.dist(tip, thumb) / 5)))
                if mode in ("paint", "erase"):
                    color = (0, 0, 0) if mode == "erase" else (255, 60, 150)
                    if circles and mode == "paint":
                        cv2.circle(canvas, tip, radius, color, 2)
                    else:
                        cv2.line(canvas, previous or tip, tip, color, 2 * radius)
                    previous = tip
                cv2.circle(frame, tip, radius, (0, 255, 255), 2)
            if mode in ("pause", "size"):
                previous = None
            cv2.copyTo(canvas, cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY), frame)
            cv2.putText(frame, f"{mode}  radius {radius}", (10, 30), 0, 0.8, (255, 255, 255), 2)
            cv2.imshow("Virtual Paint", frame)
            key = cv2.waitKey(1) & 255
            if key == ord("c"):
                canvas.fill(0)
            if key == ord("o"):
                circles = not circles
            if key == ord("q"):
                break


if __name__ == "__main__":
    main()
