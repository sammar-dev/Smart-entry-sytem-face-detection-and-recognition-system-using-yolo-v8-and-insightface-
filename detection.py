from ultralytics import YOLO
import cv2
import numpy as np

# Load a YOLOv8 model trained for face detection
# Replace with 'yolov8n-face.pt' if you have it
model = YOLO("models/yolov8s.pt")  # Use a face-specific model

def detect_and_crop_faces(frame, confidence_threshold=0.5):
    """
    Detect faces in a frame using YOLOv8 and return cropped face regions.

    Args:
        frame (numpy.ndarray): Input image frame (BGR).
        confidence_threshold (float): Confidence threshold for detection.

    Returns:
        List of tuples: Each tuple contains (cropped_face, [(x1, y1), (x2, y2)])
    """
    faces = []
    try:
        # Run detection (YOLO expects RGB)
        results = model.predict(source=frame[..., ::-1], conf=confidence_threshold, verbose=False)

        for r in results:
            boxes = r.boxes
            if boxes is None or boxes.shape[0] == 0:
                continue  # No detections

            # Loop through detections
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0].cpu().numpy())
                score = float(box.conf[0].cpu().numpy())

                if score < confidence_threshold:
                    continue

                # Ensure box is within frame bounds
                x1, y1 = max(0, x1), max(0, y1)
                x2, y2 = min(frame.shape[1], x2), min(frame.shape[0], y2)

                # Crop face region
                face_crop = frame[y1:y2, x1:x2]

                # Skip tiny/invalid crops
                if face_crop.size == 0:
                    continue

                # Resize to standard size for recognition (e.g., 112x112)
                face_crop = cv2.resize(face_crop, (112, 112), interpolation=cv2.INTER_AREA)

                faces.append((face_crop, [(x1, y1), (x2, y2)]))

    except Exception as e:
        print(f"[ERROR] Face detection failed: {e}")

    return faces
