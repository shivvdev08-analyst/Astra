import json
from pathlib import Path

from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QTimer, QPoint
from PySide6.QtGui import QPainter, QColor


class AstraOrb(QWidget):
    def __init__(self):
        super().__init__()

        self.settings_file = Path("data/settings.json")

        self.setFixedSize(200, 200)
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Animation
        self.radius = 55
        self.growing = True

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

        # Drag variables
        self.dragging = False
        self.drag_position = QPoint()

        # Load saved position
        self.load_position()

    # -----------------------------
    # Settings
    # -----------------------------
    def load_position(self):
        if self.settings_file.exists():
            with open(self.settings_file, "r") as f:
                settings = json.load(f)

            self.move(
                settings.get("x", 100),
                settings.get("y", 100)
            )
        else:
            self.move(100, 100)

    def save_position(self):
        self.settings_file.parent.mkdir(exist_ok=True)

        settings = {
            "x": self.x(),
            "y": self.y()
        }

        with open(self.settings_file, "w") as f:
            json.dump(settings, f, indent=4)

    # -----------------------------
    # Animation
    # -----------------------------
    def animate(self):
        if self.growing:
            self.radius += 0.2
            if self.radius >= 60:
                self.growing = False
        else:
            self.radius -= 0.2
            if self.radius <= 55:
                self.growing = True

        self.update()

    # -----------------------------
    # Draw Orb
    # -----------------------------
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        center_x = self.width() / 2
        center_y = self.height() / 2

        painter.setBrush(QColor(0, 255, 255, 40))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(
            int(center_x - self.radius - 10),
            int(center_y - self.radius - 10),
            int((self.radius + 10) * 2),
            int((self.radius + 10) * 2)
        )

        painter.setBrush(QColor(0, 255, 255))
        painter.drawEllipse(
            int(center_x - self.radius),
            int(center_y - self.radius),
            int(self.radius * 2),
            int(self.radius * 2)
        )

    # -----------------------------
    # Mouse Events
    # -----------------------------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.dragging = True
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self.dragging:
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )

    def mouseReleaseEvent(self, event):
        self.dragging = False

    # -----------------------------
    # Save on Close
    # -----------------------------
    def closeEvent(self, event):
        self.save_position()
        event.accept()