import sys
from PySide6.QtWidgets import QApplication
from app.ui.orb import AstraOrb


def main():
    app = QApplication(sys.argv)

    orb = AstraOrb()
    orb.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()