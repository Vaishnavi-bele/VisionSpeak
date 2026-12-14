from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSizePolicy,
    QMessageBox,
)

from PySide6.QtCore import Qt

from interface.styles import APP_STYLE
from interface.components.camera_view import CameraView
from interface.components.object_card import ObjectCard


class MainWindow(QMainWindow):

    def __init__(self, audio_manager=None, parent=None):
        super().__init__(parent)

        self.audio_manager = audio_manager
        self.worker = None
        self.discovery_count = 0

        self.setWindowTitle("VisionSpeak - Explore Your World")
        self.resize(1250, 780)
        self.setMinimumSize(950, 650)
        self.setStyleSheet(APP_STYLE)

        self.setup_ui()

    # =========================================
    # USER INTERFACE
    # =========================================

    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(28, 22, 28, 22)
        main_layout.setSpacing(18)

        # HEADER
        header_layout = QHBoxLayout()
        title_layout = QVBoxLayout()

        self.title = QLabel("🌱 VisionSpeak")
        self.title.setObjectName("appTitle")

        self.subtitle = QLabel(
            "Hello, little explorer! Let's discover something amazing."
        )
        self.subtitle.setObjectName("subtitle")

        title_layout.addWidget(self.title)
        title_layout.addWidget(self.subtitle)

        self.status_label = QLabel("● Camera ready")

        self.status_label.setStyleSheet("""
            color: #278443;
            font-size: 13px;
            font-weight: bold;
        """)

        header_layout.addLayout(title_layout)
        header_layout.addStretch()
        header_layout.addWidget(self.status_label)

        main_layout.addLayout(header_layout)

        # MAIN CONTENT
        content_layout = QHBoxLayout()
        content_layout.setSpacing(20)

        # CAMERA SECTION
        camera_container = QFrame()
        camera_container.setObjectName("cameraContainer")

        camera_layout = QVBoxLayout(camera_container)
        camera_layout.setContentsMargins(18, 18, 18, 18)
        camera_layout.setSpacing(14)

        camera_title = QLabel("🔍 Live World Explorer")
        camera_title.setObjectName("sectionTitle")

        self.camera_view = CameraView()

        self.camera_view.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        camera_layout.addWidget(camera_title)
        camera_layout.addWidget(self.camera_view, 1)

        # CAMERA CONTROLS
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(12)

        self.start_button = QPushButton("▶ Start Exploring")
        self.start_button.setObjectName("startButton")

        self.stop_button = QPushButton("■ Stop Exploring")
        self.stop_button.setObjectName("stopButton")
        self.stop_button.setEnabled(False)

        self.start_button.clicked.connect(
            self.start_camera
        )

        self.stop_button.clicked.connect(
            self.stop_camera
        )

        controls_layout.addWidget(self.start_button)
        controls_layout.addWidget(self.stop_button)

        camera_layout.addLayout(controls_layout)

        # DISCOVERY PANEL
        side_panel = QFrame()
        side_panel.setObjectName("sidePanel")

        side_panel.setMinimumWidth(290)
        side_panel.setMaximumWidth(390)

        side_layout = QVBoxLayout(side_panel)
        side_layout.setContentsMargins(16, 16, 16, 16)
        side_layout.setSpacing(12)

        discovery_title = QLabel("🎉 What Did We Discover?")
        discovery_title.setObjectName("sectionTitle")
        discovery_title.setWordWrap(True)

        intro = QLabel(
            "Point your camera at something around you. "
            "I'll help you understand the world, "
            "one discovery at a time!"
        )

        intro.setWordWrap(True)

        intro.setStyleSheet("""
            font-size: 13px;
            color: #7A806F;
        """)

        self.discovery_status = QLabel(
            "✨ Your discoveries will appear here!"
        )

        self.discovery_status.setWordWrap(True)

        self.discovery_status.setStyleSheet("""
            color: #278443;
            font-size: 12px;
            font-weight: bold;
        """)

        self.object_card = ObjectCard()

        side_layout.addWidget(discovery_title)
        side_layout.addWidget(intro)
        side_layout.addWidget(self.discovery_status)
        side_layout.addWidget(self.object_card, 1)

        content_layout.addWidget(camera_container, 3)
        content_layout.addWidget(side_panel, 1)

        main_layout.addLayout(content_layout, 1)

        # FOOTER
        footer = QLabel(
            "VisionSpeak • Learn by seeing, listening and exploring 🌱"
        )

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        footer.setStyleSheet("""
            color: #8B907F;
            font-size: 11px;
        """)

        main_layout.addWidget(footer)

        # AUDIO REPLAY
        self.object_card.speak_requested.connect(
            self.play_explanation
        )

    # =========================================
    # WORKER CONNECTIONS
    # =========================================

    def set_worker(self, worker):

        self.worker = worker

        self.worker.frame_ready.connect(
            self.camera_view.update_frame
        )

        self.worker.object_detected.connect(
            self.update_object
        )

        self.worker.speech_requested.connect(
            self.play_automatic_explanation
        )

        self.worker.error_occurred.connect(
            self.show_worker_error
        )

        self.worker.detection_started.connect(
            self.on_detection_started
        )

        self.worker.detection_stopped.connect(
            self.on_detection_stopped
        )

    # =========================================
    # AUDIO
    # =========================================

    def play_automatic_explanation(self, text):

        if self.audio_manager is not None:

            self.audio_manager.speak(
                text,
                style="discovery"
            )

    def play_explanation(self, text):

        if self.audio_manager is not None:

            self.audio_manager.speak(
                text,
                style="explanation"
            )

    # =========================================
    # CAMERA CONTROLS
    # =========================================

    def start_camera(self):

        if self.worker is None:

            self.status_label.setText(
                "● Camera worker not connected"
            )

            return

        if not self.worker.isRunning():

            self.status_label.setText(
                "● Camera worker is not running"
            )

            QMessageBox.warning(
                self,
                "VisionSpeak",
                "The camera service is not running. "
                "Please restart VisionSpeak."
            )

            return

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)

        self.status_label.setText(
            "● Starting exploration..."
        )

        self.discovery_status.setText(
            "🔎 Looking for interesting objects..."
        )

        self.worker.start_vision()

    def stop_camera(self):

        if self.worker is not None and self.worker.isRunning():

            self.stop_button.setEnabled(False)

            self.status_label.setText(
                "● Pausing exploration..."
            )

            self.worker.stop_detection()

    # =========================================
    # DETECTION STATUS
    # =========================================

    def on_detection_started(self):

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)

        self.status_label.setText(
            "● Exploring your surroundings"
        )

        self.status_label.setStyleSheet("""
            color: #278443;
            font-size: 13px;
            font-weight: bold;
        """)

    def on_detection_stopped(self):

        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)

        self.status_label.setText(
            "● Camera ready - Press Start to explore"
        )

        self.status_label.setStyleSheet("""
            color: #D47B35;
            font-size: 13px;
            font-weight: bold;
        """)

        self.discovery_status.setText(
            "✨ Ready for another discovery!"
        )

    # =========================================
    # OBJECT DISCOVERY
    # =========================================

    def update_object(
        self,
        name,
        category,
        short_description,
        full_description
    ):

        self.discovery_count += 1

        self.object_card.update_object(
            name,
            category,
            short_description,
            full_description
        )

        self.discovery_status.setText(
            f"🎉 {self.discovery_count} discovery event(s) so far!"
        )

    # =========================================
    # ERROR HANDLING
    # =========================================

    def show_worker_error(self, message):

        self.status_label.setText(
            "● Camera processing error"
        )

        self.status_label.setStyleSheet("""
            color: #C0392B;
            font-size: 13px;
            font-weight: bold;
        """)

        QMessageBox.critical(
            self,
            "VisionSpeak Error",
            message
        )

    # =========================================
    # APPLICATION SHUTDOWN
    # =========================================

    def closeEvent(self, event):

        if self.worker is not None and self.worker.isRunning():

            self.worker.stop()

            # Allow worker to release camera and audio.
            self.worker.wait(10000)

        event.accept()
