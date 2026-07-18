from PySide6.QtGui import QColor
from app.ui.orb_state import OrbState


ORB_COLORS = {
    OrbState.IDLE: QColor(0, 255, 255),          # Cyan
    OrbState.LISTENING: QColor(0, 255, 0),       # Green
    OrbState.THINKING: QColor(170, 0, 255),      # Purple
    OrbState.SPEAKING: QColor(255, 170, 0),      # Orange
    OrbState.ERROR: QColor(255, 0, 0),           # Red
}


ORB_GLOW_COLORS = {
    OrbState.IDLE: QColor(0, 255, 255, 40),
    OrbState.LISTENING: QColor(0, 255, 0, 40),
    OrbState.THINKING: QColor(170, 0, 255, 40),
    OrbState.SPEAKING: QColor(255, 170, 0, 40),
    OrbState.ERROR: QColor(255, 0, 0, 40),
}