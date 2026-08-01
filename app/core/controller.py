from app.core.event_bus import EventBus
from app.ui.orb_state import OrbState
from app.voice.speech_to_text import SpeechToText
from app.core.llm import LLM
from app.voice.text_to_speech import TextToSpeech
from PyQt6.QtCore import QThread
from app.core.conversation_worker import ConversationWorker
from app.voice.tts_worker import TTSWorker
from app.core.sentence_buffer import SentenceBuffer

class AstraController:
    def __init__(self, orb):
        self.orb = orb
        self.event_bus = EventBus()
        self.stt = SpeechToText()
        self.llm = LLM()
        self.tts = TextToSpeech()
        self.thread = None
        self.worker = None
        self._register_events()
        self.tts_thread = None
        self.tts_worker = None

    def _register_events(self):
        self.event_bus.subscribe(
            "orb:set_state",
            self.set_state
        )

        self.event_bus.subscribe(
            "voice:listen",
            self.listen
        )

    def set_state(self, state: OrbState):
        self.orb.set_state(state)

    def listen(self):
        self.set_state(OrbState.LISTENING)

        text = self.stt.listen()

        if not text:
            self.set_state(OrbState.IDLE)
            return

        print(f"\nYou: {text}")

        self.start_conversation_worker(text)


    def start_conversation_worker(self, text: str):
        self.thread = QThread()
        self.worker = ConversationWorker(self, text)

        # Move worker to thread
        self.worker.moveToThread(self.thread)

        # Signals
        self.thread.started.connect(self.worker.run)
        self.worker.response_ready.connect(self.on_response_ready)
        self.worker.finished.connect(self.thread.quit)

        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        self.thread.start()


    def on_response_ready(self, response: str):
        print()

        self.set_state(OrbState.SPEAKING)
        self.start_tts_worker(response)

    def start_tts_worker(self, text: str):
        self.tts_thread = QThread()
        self.tts_worker = TTSWorker(self.tts, text)

        # Move worker to the thread
        self.tts_worker.moveToThread(self.tts_thread)

        # Connect signals
        self.tts_thread.started.connect(self.tts_worker.run)
        self.tts_worker.finished.connect(self.tts_thread.quit)

        self.tts_worker.finished.connect(self.tts_worker.deleteLater)
        self.tts_thread.finished.connect(self.tts_thread.deleteLater)
        self.tts_worker.finished.connect(self.on_tts_finished)

        self.tts_thread.start()
    def on_tts_finished(self):
        self.set_state(OrbState.IDLE)

    def process_conversation(self, text: str):
        self.set_state(OrbState.THINKING)

        print("\nASTRA: ", end="", flush=True) 

        response = ""
        buffer = SentenceBuffer()
        for token in self.llm.stream_chat(text):
            print(token, end="", flush=True)
            response += token
            buffer.add(token)

        return response