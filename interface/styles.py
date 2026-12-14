APP_STYLE = """
QMainWindow {
    background-color: #FFF8E9;
}

QWidget {
    font-family: "Segoe UI";
    color: #315C3B;
}

QLabel#appTitle {
    font-size: 32px;
    font-weight: bold;
    color: #315C3B;
}

QLabel#subtitle {
    font-size: 14px;
    color: #78866A;
}

QLabel#sectionTitle {
    font-size: 20px;
    font-weight: bold;
    color: #315C3B;
}

QFrame#cameraContainer {
    background-color: #FFFEF8;
    border: 2px solid #E8DFC9;
    border-radius: 24px;
}

QFrame#sidePanel {
    background-color: #F2EEDC;
    border: 1px solid #E5DEC8;
    border-radius: 24px;
}

QPushButton {
    background-color: #278443;
    color: white;
    border: 2px solid #1C6B35;
    border-radius: 14px;
    padding: 13px 20px;
    font-size: 15px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #1D7137;
}

QPushButton:pressed {
    background-color: #155B2B;
}

QPushButton:disabled {
    background-color: #AAB9A4;
    border-color: #98A891;
    color: #F5F5F5;
}

QPushButton#stopButton {
    background-color: #D93636;
    border: 2px solid #B82020;
    color: white;
}

QPushButton#stopButton:hover {
    background-color: #BD2525;
}

QPushButton#stopButton:pressed {
    background-color: #981B1B;
}

QScrollArea {
    border: none;
    background: transparent;
}

QScrollBar:vertical {
    background: #F0EBDD;
    width: 9px;
    border-radius: 4px;
}

QScrollBar::handle:vertical {
    background: #B7C49F;
    border-radius: 4px;
    min-height: 25px;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}
"""