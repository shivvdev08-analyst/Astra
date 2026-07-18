from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QColor, QPainter
from PySide6.QtCore import Qt, QTimer


class AstraOrb(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ASTRA")
        self.setFixedSize(180, 180)

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )

        self.setAttribute(Qt.WA_TranslucentBackground)

        self.radius = 55
        self.growing = True

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def animate(self):
        if self.growing:
            self.radius += 0.3
            if self.radius >= 60:
                self.growing = False
        else:
            self.radius -= 0.3
            if self.radius <= 55:
                self.growing = True

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Outer glow
        painter.setBrush(QColor(0, 255, 255, 40))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(
            int(90 - self.radius - 15),
            int(90 - self.radius - 15),
            int((self.radius + 15) * 2),
            int((self.radius + 15) * 2),
        )

        # Inner orb
        painter.setBrush(QColor(0, 255, 255, 220))
        painter.drawEllipse(
            int(90 - self.radius),
            int(90 - self.radius),
            int(self.radius * 2),
            int(self.radius * 2),
        )