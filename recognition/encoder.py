from pathlib import Path
import cv2
import numpy as np

def save_face_sample(face_crop, target_path):
    target = Path(target_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(target), face_crop):
        raise OSError("Could not save the face sample.")

def load_training_data(faces_root):
    images, labels, label_to_person = [], [], {}
    root = Path(faces_root)
    if not root.exists():
        return images, np.array([], dtype=np.int32), label_to_person
    for person_dir in root.iterdir():
        if not person_dir.is_dir() or not person_dir.name.isdigit():
            continue
        label = int(person_dir.name)
        label_to_person[label] = label
        for image_path in person_dir.glob("*.png"):
            image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
            if image is not None:
                images.append(image)
                labels.append(label)
    return images, np.asarray(labels, dtype=np.int32), label_to_person

def train_recognizer(faces_root):
    images, labels, _ = load_training_data(faces_root)
    if len(images) < 2 or len(set(labels.tolist())) < 1:
        raise ValueError("Enroll at least one person with two or more face samples first.")
    model = cv2.face.LBPHFaceRecognizer_create()
    model.train(images, labels)
    return model
