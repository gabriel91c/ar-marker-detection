# Fragmente de curs

Transcriere din prezentări pentru comparație. Unele linii apar unite în fișierul PowerPoint. Configurația privată este omisă. Pentru rulare folosește sursele din proiect.

## Expert Lesson22RO · slide 23

~~~text
import cv2
import numpy as np
video = cv2.VideoCapture(0)
image = cv2.imread('shrek.png')
dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
params = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(dictionary, params)
while True:
    _, frame = video.read()
    cam_h, cam_w, _ = frame.shape
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    corners, ids, _ = detector.detectMarkers(gray)
    if ids:
        pts_src = np.float32([corners[0][0]])
        img_h, img_w, _ = image.shape
        pts_dst = np.float32([
            (0, 0), (img_w, 0),
            (img_w, img_h), (0, img_h)
        ])
        homo, _ = cv2.findHomography(pts_dst, pts_src)
        warped_image = cv2.warpPerspective(image, homo, (cam_w, cam_h))
        cv2.fillConvexPoly(frame, pts_src.astype(int), 255, 0)
        frame = frame + warped_image
    cv2.imshow('WINDOW', frame)
    cv2.waitKey(1)
~~~
