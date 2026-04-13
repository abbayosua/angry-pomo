from enum import Enum


class PressureLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


WINDOW_TITLE = "Deadline Pomodoro"
WINDOW_WIDTH = 320
WINDOW_HEIGHT = 180

BASE_OPACITY = 0.3
PRESSURE_OPACITY = {
    PressureLevel.LOW: 0.3,
    PressureLevel.MEDIUM: 0.5,
    PressureLevel.HIGH: 0.7,
    PressureLevel.CRITICAL: 0.9,
}

COLOR_GREEN = "#00FF88"
COLOR_YELLOW = "#FFD700"
COLOR_ORANGE = "#FF6B35"
COLOR_RED = "#FF0040"

PRESSURE_COLORS = {
    PressureLevel.LOW: COLOR_GREEN,
    PressureLevel.MEDIUM: COLOR_YELLOW,
    PressureLevel.HIGH: COLOR_ORANGE,
    PressureLevel.CRITICAL: COLOR_RED,
}

FONT_BASE_SIZE = 28
FONT_MAX_SIZE = 48

PRESSURE_THRESHOLDS = {
    PressureLevel.LOW: 0.5,
    PressureLevel.MEDIUM: 0.25,
    PressureLevel.HIGH: 0.1,
    PressureLevel.CRITICAL: 0.0,
}

POMODORO_WORK_DURATION = 25 * 60
POMODORO_BREAK_DURATION = 5 * 60
LONG_BREAK_DURATION = 15 * 60
SESSIONS_BEFORE_LONG_BREAK = 4

ALERT_SOUND_ENABLED = True
