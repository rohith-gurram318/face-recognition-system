
import cv2
from recognition.encoder import load_training_data


def recognize_face(face_crop, faces_root, threshold=75):
    """
    Recognize a face using the consented participant samples.
    Lower LBPH distance indicates a closer match.
    """

    images, labels, label_map = load_training_data(faces_root)

    if len(images) < 1:
        return None, None

    model = cv2.face.LBPHFaceRecognizer_create(
        radius=1,
        neighbors=8,
        grid_x=8,
        grid_y=8
    )

    model.train(images, labels)

    label, distance = model.predict(face_crop)

    if distance <= float(threshold) and label in label_map:
        return label, float(distance)

    return None, float(distance)