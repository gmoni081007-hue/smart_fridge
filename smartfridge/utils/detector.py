import os
from pathlib import Path

try:
    from ultralytics import YOLO
except Exception:  # pragma: no cover - optional dependency fallback
    YOLO = None

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "yolo8n.pt"

COMMON_FOOD_LABELS = {
    "apple",
    "banana",
    "orange",
    "carrot",
    "broccoli",
    "sandwich",
    "pizza",
    "donut",
    "cake",
    "hot dog",
    "bowl",
    "cup",
    "bottle",
    "wine glass",
    "fork",
    "knife",
    "spoon",
    "banana",
}


def detect_food_items(image_path: str):
    """Detect food-like items in an uploaded image with YOLOv8."""
    if YOLO is None:
        return []

    model_path = str(MODEL_PATH if MODEL_PATH.exists() else "yolov8n.pt")
    model = YOLO(model_path)

    results = model(image_path, conf=0.25, stream=False)[0]
    detections = []

    for box in results.boxes:
        label = model.names[int(box.cls[0])].lower()
        confidence = round(float(box.conf[0]), 2)
        if label in COMMON_FOOD_LABELS:
            detections.append({"label": label, "confidence": confidence})

    if not detections:
        return []

    return sorted(detections, key=lambda item: item["confidence"], reverse=True)
