import cv2
import numpy as np

def calculate_severity(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (224, 224))

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower = np.array([10, 40, 40])
    upper = np.array([35, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    infected = np.sum(mask > 0)
    total = mask.size

    percent = (infected / total) * 100

    if percent < 15:
        return "Mild", percent
    elif percent < 40:
        return "Moderate", percent
    else:
        return "Severe", percent
