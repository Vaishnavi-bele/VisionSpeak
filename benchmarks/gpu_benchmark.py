import time
import cv2
import torch
from ultralytics import YOLO


MODEL_PATH = "yolov8n.pt"
IMAGE_SIZE = 320
WARMUP_RUNS = 10
BENCHMARK_RUNS = 100
ROUNDS = 5


def capture_frame():
    """Capture one frame from the webcam."""
    camera = cv2.VideoCapture(0)

    try:
        if not camera.isOpened():
            raise RuntimeError("Could not open webcam.")

        success, frame = camera.read()

        if not success:
            raise RuntimeError("Camera capture failed.")

        return frame

    finally:
        camera.release()


def synchronize(device):
    """Wait for GPU operations to finish."""
    if device == "0":
        torch.cuda.synchronize()


def run_test(model, frame, device):
    """Benchmark model inference on the selected device."""

    # Warmup
    for _ in range(WARMUP_RUNS):
        model.predict(
            frame,
            imgsz=IMAGE_SIZE,
            device=device,
            verbose=False
        )

    synchronize(device)

    # Actual benchmark
    start = time.perf_counter()

    for _ in range(BENCHMARK_RUNS):
        model.predict(
            frame,
            imgsz=IMAGE_SIZE,
            device=device,
            verbose=False
        )

    synchronize(device)

    elapsed = time.perf_counter() - start

    return BENCHMARK_RUNS / elapsed


def main():
    print("=" * 45)
    print("        VISIONSPEAK GPU BENCHMARK")
    print("=" * 45)

    if not torch.cuda.is_available():
        print("CUDA unavailable. GPU benchmark skipped.")
        devices = ["cpu"]
    else:
        print("GPU:", torch.cuda.get_device_name(0))
        devices = ["cpu", "0"]

    frame = capture_frame()

    print("\nLoading YOLO model...")
    model = YOLO(MODEL_PATH)

    results = {device: [] for device in devices}

    for round_no in range(ROUNDS):

        # Alternate execution order to reduce order bias.
        order = devices.copy()

        if round_no % 2 == 1:
            order.reverse()

        for device in order:
            fps = run_test(model, frame, device)
            results[device].append(fps)

            name = "GPU" if device == "0" else "CPU"

            print(
                f"Round {round_no + 1} | "
                f"{name}: {fps:.2f} FPS"
            )

    print("\n" + "=" * 45)
    print("              FINAL RESULTS")
    print("=" * 45)

    averages = {}

    for device, measurements in results.items():
        average = sum(measurements) / len(measurements)
        averages[device] = average

        name = "GPU" if device == "0" else "CPU"

        print(f"{name} average: {average:.2f} FPS")

    if "0" in averages:
        difference = averages["0"] - averages["cpu"]

        print(f"\nGPU vs CPU difference: {difference:+.2f} FPS")

    print("\nBenchmark completed.")


if __name__ == "__main__":
    main()
