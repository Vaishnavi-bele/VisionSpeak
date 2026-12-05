import cv2
import numpy as np
from camera import Camera

def main():

    camera = Camera()

    try:
        # 1. Initialize camera
        camera.start()
        print("\n--- SINGLE FRAME TEST ---")
        
        # 2. Capture one frame
        frame = camera.read_frame()
        print("Original shape:", frame.shape)
        print("Original dtype:", frame.dtype)

        # 3. Test resizing
        resized_frame = camera.resize_frame(frame)
        print("\n--- RESIZING TEST ---")
        print("Resized shape:", resized_frame.shape)

        # 4. Test RGB conversion
        rgb_frame = camera.convert_to_rgb(frame)

        print("\n--- COLOR CONVERSION TEST ---")
        print("BGR pixel:", frame[100, 100])
        print("RGB pixel:", rgb_frame[100, 100])

        # 5. Test normalization
        normalized_frame = camera.normalize_frame(rgb_frame)

        print("\n--- NORMALIZATION TEST ---")
        print("Normalized shape:", normalized_frame.shape)
        print("Normalized dtype:", normalized_frame.dtype)
        print("Minimum:", normalized_frame.min())
        print("Maximum:", normalized_frame.max())

        # 6. Test complete preprocessing
        processed_frame = camera.preprocess_frame(frame)

        print("\n--- PREPROCESSING TEST ---")
        print("Processed shape:", processed_frame.shape)
        print("Processed dtype:", processed_frame.dtype)

        # 7. Test continuous live video
        print("\nLive camera started. Press Q to exit.")

        for frame in camera.get_frames():
            cv2.imshow("VisionSpeak Live Camera", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except Exception as error:
        print("Camera test failed:", error)

    finally:
        # 8. Release resources
        camera.stop()
        cv2.destroyAllWindows()

        print("\nCamera test completed.")


if __name__ == "__main__":
    main()
