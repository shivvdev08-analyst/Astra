import sys

from PySide6.QtWidgets import QApplication

from app.core.controller import AstraController
from app.ui.orb import AstraOrb
from app.ui.tray import AstraTray


def main():
    app = QApplication(sys.argv)

    # Keep the application running even if the window is hidden
    app.setQuitOnLastWindowClosed(False)

    # Create UI
    orb = AstraOrb()

    # Create Controller
    controller = AstraController(orb)
    orb.controller = controller
    # Create System Tray
    tray = AstraTray(orb)
    tray.show()

    # Show Orb
    orb.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()