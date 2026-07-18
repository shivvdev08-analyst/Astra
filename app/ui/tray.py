from PySide6.QtWidgets import (
    QSystemTrayIcon,
    QMenu
)
from PySide6.QtGui import QAction, QIcon


class AstraTray(QSystemTrayIcon):
    def __init__(self, orb):
        super().__init__()

        self.orb = orb

        self.setIcon(QIcon())

        menu = QMenu()

        show_action = QAction("Show / Hide ASTRA")
        exit_action = QAction("Exit")

        show_action.triggered.connect(self.toggle_window)
        exit_action.triggered.connect(self.exit_app)

        menu.addAction(show_action)
        menu.addSeparator()
        menu.addAction(exit_action)

        self.setContextMenu(menu)

        self.activated.connect(self.on_click)

    def toggle_window(self):
        if self.orb.isVisible():
            self.orb.hide()
        else:
            self.orb.show()
            self.orb.activateWindow()

    def on_click(self, reason):
        if reason == QSystemTrayIcon.DoubleClick:
            self.toggle_window()

    def exit_app(self):
        self.orb.close()