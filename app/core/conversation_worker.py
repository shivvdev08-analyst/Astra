from PyQt6.QtCore import QObject, pyqtSignal


class ConversationWorker(QObject):
    finished = pyqtSignal()
    response_ready = pyqtSignal(str)

    def __init__(self, controller, text):
        super().__init__()
        self.controller = controller
        self.text = text

    def run(self):
        try:
            response = self.controller.process_conversation(self.text)
            self.response_ready.emit(response)
        finally:
            self.finished.emit()