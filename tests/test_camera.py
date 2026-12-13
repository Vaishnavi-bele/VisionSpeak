import cv2
from vision_system.camera import Camera

def main():
    camera = Camera()

    try:
        camera.start()

        print("\nCamera feed test started.")
        print("Press Q to exit.")

        while True:
            frame = camera.read_frame()

            cv2.imshow("VisionSpeak Camera Test", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.stop()
        cv2.destroyAllWindows()

    print("Camera test completed.")


if __name__ == "__main__":
    main()
