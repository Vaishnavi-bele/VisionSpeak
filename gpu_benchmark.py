import time
import cv2
import torch
from ultralytics import YOLO

camera = cv2.VideoCapture(0)
success, frame = camera.read()
camera.release()

if not success:
    raise RuntimeError("Camera capture failed")

model = YOLO("yolov8n.pt")

def run_test(device, runs=100):
    for _ in range(10):
        model.predict(frame, imgsz=320, device=device, verbose=False)

    if device == "0":
        torch.cuda.synchronize()

    start = time.perf_counter()

    for _ in range(runs):
        model.predict(frame, imgsz=320, device=device, verbose=False)

    if device == "0":
        torch.cuda.synchronize()

    return runs / (time.perf_counter() - start)

results = {"cpu": [], "gpu": []}

for round_no in range(5):
    order = ["cpu", "gpu"] if round_no % 2 == 0 else ["gpu", "cpu"]

    for device in order:
        fps = run_test("0" if device == "gpu" else "cpu")
        results[device].append(fps)
        print(f"Round {round_no + 1} | {device.upper()}: {fps:.2f} FPS")

print("\nFINAL RESULTS")
print(f"CPU average: {sum(results['cpu']) / 5:.2f} FPS")

print(f"GPU average: {sum(results['gpu']) / 5:.2f} FPS")
