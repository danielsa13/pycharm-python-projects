from ultralytics import YOLO

# Load a pre-trained YOLOv8 model
model = YOLO("yolov8n.pt")  # 'n' = nano, fastest for real-time

# Run detection on webcam stream
model.predict(
    source=0,
    classes=[39],
    show=True
)  # source=0 means default webcam