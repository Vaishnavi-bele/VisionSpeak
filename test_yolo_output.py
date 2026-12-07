from ultralytics import YOLO

# Load model
model = YOLO("yolov8n.pt")

# Run detection
results = model.predict(
    source="bus.jpg",
    conf=0.25,
    device="cpu"
)

# Get first image result
result = results[0]

# Inspect image information
print("Original image shape:", result.orig_shape)

# Inspect detection boxes
print("Bounding boxes:", result.boxes.xyxy)

# Inspect confidence scores
print("Confidence scores:", result.boxes.conf)

# Inspect class IDs
print("Class IDs:", result.boxes.cls)

# Inspect class names
print("Class names:", result.names)