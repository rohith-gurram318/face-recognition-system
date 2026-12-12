import cv2
import numpy as np

def detect_faces(image_bytes, min_size=80):
    """Return grayscale face crops detected by OpenCV's bundled Haar cascade."""
    data = np.frombuffer(image_bytes, dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("The uploaded image could not be read.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(cascade_path)
    if detector.empty():
        raise RuntimeError("OpenCV face detector could not be loaded.")
    faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5,
                                      minSize=(min_size, min_size))
    crops = []
    for (x, y, w, h) in faces:
        crop = gray[y:y+h, x:x+w]
        crop = cv2.resize(crop, (200, 200))
        crops.append(crop)
    return crops
