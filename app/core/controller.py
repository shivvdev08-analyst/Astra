from app.core.event_bus import EventBus
from app.ui.orb_state import OrbState
from app.voice.speech_to_text import SpeechToText
from app.core.llm import LLM

class AstraController:
    def __init__(self, orb):
        self.orb = orb
        self.event_bus = EventBus()
        self.stt = SpeechToText()
        self.llm = LLM()

        self._register_events()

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

        self.set_state(OrbState.THINKING)

        print(f"\nYou: {text}")

        if not text:
         self.set_state(OrbState.IDLE)
         return
        

        response = self.llm.chat(text)

        
        print(f"\nASTRA: {response}")
        self.set_state(OrbState.IDLE)