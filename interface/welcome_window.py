
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QProgressBar,
    QApplication
)

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


class WelcomeWindow(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("VisionSpeak")
        self.setFixedSize(650, 430)

        self.setWindowFlags(
            Qt.WindowType.Window
            | Qt.WindowType.WindowTitleHint
            | Qt.WindowType.WindowCloseButtonHint
        )

        self.setStyleSheet("""
            QWidget {
                background-color: #F8FAF3;
                color: #283A2D;
            }

            QLabel#logo {
                font-size: 38px;
                font-weight: bold;
                color: #278443;
            }

            QLabel#tagline {
                font-size: 17px;
                color: #566B58;
            }

            QLabel#message {
                font-size: 14px;
                color: #6B796B;
            }

            QProgressBar {
                border: none;
                background-color: #E4EBDD;
                border-radius: 5px;
                height: 9px;
            }

            QProgressBar::chunk {
                background-color: #42A45D;
                border-radius: 5px;
            }
        """)

        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            55, 45, 55, 40
        )

        main_layout.setSpacing(20)

        main_layout.addStretch()

        # Logo / Brand
        self.logo = QLabel("🌱 VisionSpeak")

        self.logo.setObjectName("logo")

        self.logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(self.logo)

        # Tagline
        self.tagline = QLabel(
            "See the world. Discover its wonders."
        )

        self.tagline.setObjectName("tagline")

        self.tagline.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(self.tagline)

        main_layout.addSpacing(25)

        # Welcome message
        self.welcome_message = QLabel(
            "Hello, little explorer!"
        )

        self.welcome_message.setFont(
            QFont("Segoe UI", 23, QFont.Weight.Bold)
        )

        self.welcome_message.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.welcome_message.setStyleSheet(
            "color: #278443;"
        )

        main_layout.addWidget(self.welcome_message)

        # Startup status
        self.status_label = QLabel(
            "Preparing your discovery adventure..."
        )

        self.status_label.setObjectName("message")

        self.status_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(self.status_label)

        main_layout.addSpacing(15)

        # Indeterminate progress bar
        self.progress_bar = QProgressBar()

        self.progress_bar.setRange(0, 0)

        self.progress_bar.setTextVisible(False)

        main_layout.addWidget(self.progress_bar)

        main_layout.addSpacing(15)

        # Footer
        self.footer = QLabel(
            "Learn by seeing, listening and exploring."
        )

        self.footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.footer.setStyleSheet("""
            color: #899488;
            font-size: 12px;
        """)

        main_layout.addWidget(self.footer)

        main_layout.addStretch()

    # =====================================
    # UPDATE STARTUP MESSAGE
    # =====================================

    def set_status(self, message):

        self.status_label.setText(message)

        QApplication.processEvents()

    # =====================================
    # SHOW STARTUP COMPLETION
    # =====================================

    def show_ready(self):

        self.progress_bar.setRange(0, 1)
        self.progress_bar.setValue(1)

        self.status_label.setText(
            "Your discovery adventure is ready!"
        )

        self.welcome_message.setText(
            "Let's explore together!"
        )
