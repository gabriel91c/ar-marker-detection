import cv2


def frames():
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Camera 0 unavailable")
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                break
            yield frame
            if cv2.waitKey(1) & 255 == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()
