from recognition.detector import detect_faces

def test_invalid_image_is_rejected():
    try:
        detect_faces(b"not an image")
    except ValueError:
        assert True
    else:
        assert False, "Invalid image should raise ValueError"
