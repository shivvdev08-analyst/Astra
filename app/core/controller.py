from app.core.event_bus import EventBus
from app.ui.orb_state import OrbState


class AstraController:
    def __init__(self, orb):
        self.orb = orb
        self.event_bus = EventBus()

        self._register_events()

    def _register_events(self):
        self.event_bus.subscribe(
            "orb:set_state",
            self.set_state
        )

    def set_state(self, state: OrbState):
        self.orb.set_state(state)