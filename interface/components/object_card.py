from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QScrollArea,
    QListWidget,
    QListWidgetItem,
)
from PySide6.QtCore import Qt, Signal

class ObjectCard(QFrame):

    speak_requested = Signal(str)

    CATEGORY_EMOJIS = {
        "Living Being": "🧑",
        "Animal": "🐾",
        "Vehicle": "🚗",
        "Road Safety": "🚦",
        "Safety Equipment": "🦺",
        "Public Equipment": "🏛️",
        "Furniture": "🪑",
        "Personal Item": "🎒",
        "Daily Use Object": "🧴",
        "Clothing": "👕",
        "Travel Item": "🧳",
        "Sports Equipment": "⚽",
        "Recreation": "🪁",
        "Kitchenware": "🍽️",
        "Fruit": "🍎",
        "Vegetable": "🥦",
        "Food": "🍕",
        "Plant": "🌱",
        "Sanitary Equipment": "🚽",
        "Electronic Device": "💻",
        "Computer Accessory": "⌨️",
        "Electronic Accessory": "📱",
        "Kitchen Appliance": "🍳",
        "Household Fixture": "🚪",
        "Learning Object": "📚",
        "Timekeeping Device": "⏰",
        "Household Decoration": "🪴",
        "Tool": "🛠️",
        "Toy": "🧸",
        "Personal Care Appliance": "💨",
        "Personal Care Object": "🪥",
        "Unknown": "🔎",
    }

    def __init__(self, parent=None):
        super().__init__(parent)

        self.full_description = ""
        self.discovery_history = []

        self.setObjectName("objectCard")

        self.setStyleSheet("""
            QFrame#objectCard {
                background-color: #FFFEF8;
                border: 2px solid #E6DDBF;
                border-radius: 20px;
            }

            QLabel {
                border: none;
                background: transparent;
            }

            QListWidget {
                background-color: #FFF8E9;
                border: 1px solid #E6DDBF;
                border-radius: 12px;
                padding: 5px;
                font-size: 13px;
                color: #42483D;
            }

            QListWidget::item {
                padding: 9px;
                border-radius: 8px;
            }

            QListWidget::item:selected {
                background-color: #DDEEDC;
                color: #245C32;
                font-weight: bold;
            }

            QPushButton {
                background-color: #278443;
                color: white;
                border: 2px solid #1C6B35;
                border-radius: 14px;
                padding: 13px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1D7137;
            }

            QPushButton:disabled {
                background-color: #A7B5A1;
                border-color: #91A18A;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        # Heading
        self.heading = QLabel("✨ Let's Discover!")

        self.heading.setStyleSheet(
            "font-size: 19px; font-weight: bold; color: #315C3B;"
        )

        # Discovery history heading
        self.history_heading = QLabel("🧭 Things We Discovered")

        self.history_heading.setStyleSheet(
            "font-size: 15px; font-weight: bold; color: #315C3B;"
        )

        # Discovery history list
        self.history_list = QListWidget()
        self.history_list.setMinimumHeight(75)
        self.history_list.setMaximumHeight(125)

        self.history_list.setToolTip(
            "Select an object to revisit its explanation."
        )

        self.history_list.currentRowChanged.connect(
            self.show_history_item
        )

        # Current object name
        self.object_name = QLabel("Waiting for an object...")

        self.object_name.setWordWrap(True)

        self.object_name.setStyleSheet(
            "font-size: 23px; font-weight: bold; color: #D56B32;"
        )

        # Object category
        self.category = QLabel("🔎 Ready to explore")

        self.category.setWordWrap(True)

        self.category.setStyleSheet(
            "font-size: 14px; font-weight: bold; color: #607B4E;"
        )

        # Short description
        self.short_description = QLabel(
            "Start the camera and show me something interesting!"
        )

        self.short_description.setWordWrap(True)

        self.short_description.setStyleSheet(
            "font-size: 14px; font-weight: bold; color: #607B4E;"
            "padding: 3px;"
        )

        # Complete explanation
        self.description = QLabel(
            "Let's learn about the world together!"
        )

        self.description.setWordWrap(True)

        self.description.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.description.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        self.description.setStyleSheet(
            "font-size: 14px; color: #42483D; padding: 5px;"
        )

        # Scrollable explanation area
        self.description_scroll = QScrollArea()

        self.description_scroll.setWidgetResizable(True)

        self.description_scroll.setMinimumHeight(180)

        self.description_scroll.setWidget(
            self.description
        )

        # Audio replay
        self.audio_button = QPushButton(
            "🔊 Listen to Explanation"
        )

        self.audio_button.setEnabled(False)

        self.audio_button.clicked.connect(
            self.play_explanation
        )

        # Layout
        layout.addWidget(self.heading)

        layout.addWidget(self.history_heading)

        layout.addWidget(self.history_list)

        layout.addWidget(self.object_name)

        layout.addWidget(self.category)

        layout.addWidget(self.short_description)

        layout.addWidget(self.description_scroll, 1)

        layout.addWidget(self.audio_button)

    def update_object(
        self,
        name,
        category,
        short_description,
        full_description
    ):

        # Save the new discovery
        discovery = {
            "name": name,
            "category": category,
            "short_description": short_description,
            "full_description": full_description,
        }

        self.discovery_history.append(discovery)

        emoji = self.CATEGORY_EMOJIS.get(
            category,
            "🔎"
        )

        # Add the discovery to history
        history_item = QListWidgetItem(
            f"{emoji}  {name.title()}  ·  {category}"
        )

        history_item.setToolTip(
            short_description
        )

        self.history_list.addItem(history_item)

        # Select the latest discovery
        self.history_list.setCurrentRow(
            len(self.discovery_history) - 1
        )

        # Display the latest discovery
        self.display_discovery(discovery)

    def display_discovery(self, discovery):

        name = discovery["name"]
        category = discovery["category"]

        short_description = discovery["short_description"]

        full_description = discovery["full_description"]

        emoji = self.CATEGORY_EMOJIS.get(
            category,
            "🔎"
        )

        self.full_description = full_description

        self.heading.setText(
            "🎉 Look What We Found!"
        )

        self.object_name.setText(
            f"✨ {name.title()}"
        )

        self.category.setText(
            f"{emoji} Category: {category}"
        )

        self.short_description.setText(
            short_description
        )

        # Display the complete explanation without truncation
        self.description.setText(
            full_description
        )

        self.audio_button.setEnabled(
            bool(full_description)
        )

        self.description_scroll.verticalScrollBar().setValue(0)

    def show_history_item(self, row):

        if row < 0 or row >= len(self.discovery_history):
            return

        discovery = self.discovery_history[row]

        self.display_discovery(discovery)

    def play_explanation(self):

        if self.full_description:

            self.speak_requested.emit(
                self.full_description
            )
