import sys

from PySide6.QtWidgets import (
    QApplication,
    QMessageBox
)

from PySide6.QtCore import QTimer

from application.startup_worker import StartupWorker

from interface.welcome_window import WelcomeWindow
from interface.main_window import MainWindow
class VisionSpeakApplication:

    def __init__(self):

        self.app = QApplication(sys.argv)

        self.app.setApplicationName("VisionSpeak")

        self.welcome_window = None
        self.main_window = None
        self.worker = None

        self.startup_completed = False
        self.shutting_down = False

    # =========================================
    # START APPLICATION
    # =========================================

    def start(self):

        # Show welcome screen immediately.
        self.welcome_window = WelcomeWindow()

        self.welcome_window.show()

        # Create persistent startup worker.
        self.worker = StartupWorker()

        # Connect startup signals.
        self.worker.startup_progress.connect(
            self.update_startup_progress
        )

        self.worker.startup_ready.connect(
            self.on_startup_ready
        )

        self.worker.startup_failed.connect(
            self.on_startup_failed
        )

        self.worker.error_occurred.connect(
            self.on_worker_error
        )

        # Begin background initialization.
        self.worker.start()

        # Handle application shutdown.
        self.app.aboutToQuit.connect(
            self.shutdown
        )

        return self.app.exec()

    # =========================================
    # STARTUP PROGRESS
    # =========================================

    def update_startup_progress(self, message):

        if self.welcome_window is not None:

            self.welcome_window.set_status(
                message
            )

    # =========================================
    # STARTUP COMPLETED
    # =========================================

    def on_startup_ready(self, controller):

        if self.shutting_down:
            return

        self.startup_completed = True

        self.welcome_window.show_ready()

        # Give the ready message a moment to appear.
        QTimer.singleShot(
            1000,
            self.open_main_window
        )

    # =========================================
    # OPEN MAIN APPLICATION
    # =========================================

    def open_main_window(self):

        if self.shutting_down:
            return

        if not self.startup_completed:
            return

        controller = self.worker.controller

        if controller is None:
            return

        self.main_window = MainWindow(
            audio_manager=controller.audio
        )

        self.main_window.set_worker(
            self.worker
        )

        self.main_window.show()

        # Close welcome screen after main window appears.
        if self.welcome_window is not None:

            self.welcome_window.close()
            self.welcome_window = None

    # =========================================
    # STARTUP FAILURE
    # =========================================

    def on_startup_failed(self, message):

        if self.shutting_down:
            return

        QMessageBox.critical(
            self.welcome_window,
            "VisionSpeak Startup Error",
            "VisionSpeak could not initialize.\n\n"
            f"Details: {message}"
        )

        self.shutdown()
        self.app.quit()

    # =========================================
    # WORKER ERROR
    # =========================================

    def on_worker_error(self, message):

        if self.shutting_down:
            return

        # Before the main window appears, this is
        # an initialization failure.
        if self.main_window is None:

            self.on_startup_failed(message)

    # =========================================
    # APPLICATION SHUTDOWN
    # =========================================

    def shutdown(self):

        if self.shutting_down:
            return

        self.shutting_down = True

        print("\n[APPLICATION] Shutting down VisionSpeak...")

        if self.worker is not None:

            if self.worker.isRunning():

                self.worker.stop()

                if not self.worker.wait(10000):

                    print(
                        "[APPLICATION] Worker shutdown timed out."
                    )

        print("[APPLICATION] Shutdown completed.")


# =============================================
# APPLICATION ENTRY POINT
# =============================================

def main():

    application = VisionSpeakApplication()

    exit_code = application.start()

    sys.exit(exit_code)


if __name__ == "__main__":

    main()
