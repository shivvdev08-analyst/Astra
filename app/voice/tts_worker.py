from PyQt6.QtCore import QObject, pyqtSignal


class TTSWorker(QObject):
    finished = pyqtSignal()

    def __init__(self, tts, text):
        super().__init__()
        self.tts = tts
        self.text = text

    def run(self):
        try:
            self.tts.speak(self.text)
        finally:
            self.finished.emit()