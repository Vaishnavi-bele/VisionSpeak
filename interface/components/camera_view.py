from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QImage

class CameraView(QLabel):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setMinimumSize(640, 420)

        self.setText("Camera feed will appear here")

        self.setStyleSheet("""
            QLabel {
                background-color: #F4F1E8;
                color: #66715C;
                border: 2px dashed #A7B49A;
                border-radius: 16px;
                font-size: 16px;
                padding: 12px;
            }
        """)

    def update_frame(self, frame):

        height, width, channels = frame.shape

        bytes_per_line = channels * width

        image = QImage(
            frame.data,
            width,
            height,
            bytes_per_line,
            QImage.Format.Format_BGR888
        )

        pixmap = QPixmap.fromImage(image)

        self.setPixmap(
            pixmap.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )
