import insightface
import numpy as np
import os
from PIL import Image
import cv2

# ========================
# Paths
# ========================
MODEL_DIR = r"E:\smart entry system\models\buffalo_l"
KNOWN_FACES_DIR = "models/known_faces"
known_embeddings = []
known_names = []

# ========================
# Initialize InsightFace
# ========================
face_app = insightface.app.FaceAnalysis(
    root=MODEL_DIR,  # 👈 Load models from your local folder
    name="buffalo_l",
    providers=['CPUExecutionProvider']
)
face_app.prepare(ctx_id=0)  # Only ctx_id

# ========================
# Load Known Faces
# ========================
def load_known_faces():
    """
    Load all known faces from folder and compute embeddings.
    """
    global known_embeddings, known_names
    known_embeddings.clear()
    known_names.clear()

    if not os.path.exists(KNOWN_FACES_DIR):
        os.makedirs(KNOWN_FACES_DIR)

    for filename in os.listdir(KNOWN_FACES_DIR):
        if filename.lower().endswith((".jpg", ".png", ".jpeg")):
            img_path = os.path.join(KNOWN_FACES_DIR, filename)
            try:
                img = cv2.imread(img_path)
                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                faces = face_app.get(img)
                if faces:
                    embedding = faces[0].embedding
                    known_embeddings.append(embedding)
                    name = os.path.splitext(filename)[0]
                    known_names.append(name)
                    print(f"[INFO] Loaded embedding for {name}")
                else:
                    print(f"[WARNING] No face found in {filename}. Skipping.")
            except Exception as e:
                print(f"[ERROR] Could not process {filename}: {e}")

    print(f"[INFO] Total known faces loaded: {len(known_names)}")
    return known_embeddings, known_names

# ========================
# Recognize Face
# ========================
def recognize_face(face_img, threshold=0.4):
    """
    Recognize a face using InsightFace embeddings.
    """
    # Ensure face is resized and in RGB
    face_img_resized = cv2.resize(face_img, (640, 640))
    face_img_rgb = cv2.cvtColor(face_img_resized, cv2.COLOR_BGR2RGB)
    faces = face_app.get(face_img_rgb)

    if faces:
        query_embedding = faces[0].embedding
        if not known_embeddings:
            print("[WARNING] No known embeddings loaded.")
            return "Unknown", 0.0

        # Cosine similarity
        similarities = np.dot(known_embeddings, query_embedding) / (
            np.linalg.norm(known_embeddings, axis=1) * np.linalg.norm(query_embedding) + 1e-5
        )
        best_match_index = np.argmax(similarities)
        confidence_score = similarities[best_match_index]

        print(f"[DEBUG] Similarities: {similarities}")  # Debug
        print(f"[DEBUG] Best Match: {known_names[best_match_index]} ({confidence_score:.2f})")

        if confidence_score >= threshold:
            return known_names[best_match_index], round(confidence_score, 2)

    print("[DEBUG] No face recognized or below threshold.")
    return "Unknown", 0.0

# ========================
# Update Known Faces
# ========================
def update_known_faces(uploaded_files, person_name=None):
    """
    Save new faces to disk and reload embeddings.
    """
    if not os.path.exists(KNOWN_FACES_DIR):
        os.makedirs(KNOWN_FACES_DIR)

    for uploaded_file in uploaded_files:
        try:
            if isinstance(uploaded_file, Image.Image):  # Direct PIL Image
                img = uploaded_file
                save_name = f"{person_name}.jpg" if person_name else "unknown.jpg"
            else:  # Streamlit UploadedFile or file-like object
                img = Image.open(uploaded_file).convert("RGB")
                base_name = person_name if person_name else os.path.splitext(getattr(uploaded_file, 'name', 'unknown'))[0]
                save_name = f"{base_name}.jpg"

            save_path = os.path.join(KNOWN_FACES_DIR, save_name)
            img.save(save_path)
            print(f"[INFO] Enrolled face saved: {save_path}")

        except Exception as e:
            file_name = getattr(uploaded_file, 'name', 'PIL_Image')
            print(f"[ERROR] Failed to save {file_name}: {e}")

    # Reload embeddings without spamming console
    print("[INFO] Reloading known faces...")
    load_known_faces()
