import argparse

import cv2
import numpy as np
from camera import frames

dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
detector = cv2.aruco.ArucoDetector(dictionary, cv2.aruco.DetectorParameters())


def overlay(frame, image):
    corners, ids, _ = detector.detectMarkers(frame)
    height, width = image.shape[:2]
    source = np.float32([[0, 0], [width-1, 0], [width-1, height-1], [0, height-1]])
    for marker in corners:
        target = marker.reshape(4, 2)
        transform = cv2.getPerspectiveTransform(source, target)
        warped = cv2.warpPerspective(image, transform, frame.shape[1::-1])
        mask = np.zeros(frame.shape[:2], np.uint8)
        cv2.fillConvexPoly(mask, target.astype(np.int32), 255)
        cv2.copyTo(warped, mask, frame)
    return len(corners)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    if args.generate:
        marker = cv2.aruco.generateImageMarker(dictionary, 1, 400)
        cv2.imwrite("marker.png", np.pad(marker, 50, constant_values=255))
    else:
        image = cv2.imread("shapes.png")
        for frame in frames():
            overlay(frame, image)
            cv2.imshow("AR", frame)
