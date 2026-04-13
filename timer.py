import threading
import time
from datetime import datetime, timedelta
from typing import Callable, Optional

from config import (
    LONG_BREAK_DURATION,
    POMODORO_BREAK_DURATION,
    POMODORO_WORK_DURATION,
    PRESSURE_THRESHOLDS,
    PRESSURE_OPACITY,
    PressureLevel,
    SESSIONS_BEFORE_LONG_BREAK,
)


class Timer:
    def __init__(self, on_tick: Callable, on_complete: Callable):
        self.on_tick = on_tick
        self.on_complete = on_complete
        self._running = False
        self._paused = False
        self._total_seconds = 0
        self._remaining_seconds = 0
        self._deadline: Optional[datetime] = None
        self._thread: Optional[threading.Thread] = None
        self._sessions_completed = 0
        self._current_phase = "work"

    @property
    def remaining_seconds(self) -> int:
        return self._remaining_seconds

    @property
    def total_seconds(self) -> int:
        return self._total_seconds

    @property
    def is_running(self) -> bool:
        return self._running and not self._paused

    @property
    def is_paused(self) -> bool:
        return self._paused

    @property
    def sessions_completed(self) -> int:
        return self._sessions_completed

    @property
    def current_phase(self) -> str:
        return self._current_phase

    def start(self, duration_seconds: int = POMODORO_WORK_DURATION):
        self._total_seconds = duration_seconds
        self._remaining_seconds = duration_seconds
        self._deadline = datetime.now() + timedelta(seconds=duration_seconds)
        self._running = True
        self._paused = False
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def pause(self):
        self._paused = True

    def resume(self):
        if self._paused:
            self._paused = False
            self._deadline = datetime.now() + timedelta(seconds=self._remaining_seconds)

    def stop(self):
        self._running = False
        self._paused = False
        self._remaining_seconds = 0

    def _run(self):
        while self._running and self._remaining_seconds > 0:
            if not self._paused:
                self._remaining_seconds = max(0, int((self._deadline - datetime.now()).total_seconds()))
                pressure = self.get_pressure_level()
                opacity = PRESSURE_OPACITY[pressure]
                self.on_tick(self._remaining_seconds, pressure, opacity)
            time.sleep(0.1)

        if self._running:
            self._on_phase_complete()

    def _on_phase_complete(self):
        if self._current_phase == "work":
            self._sessions_completed += 1
            if self._sessions_completed % SESSIONS_BEFORE_LONG_BREAK == 0:
                next_duration = LONG_BREAK_DURATION
            else:
                next_duration = POMODORO_BREAK_DURATION
            self._current_phase = "break"
        else:
            next_duration = POMODORO_WORK_DURATION
            self._current_phase = "work"

        self.on_complete(self._current_phase, next_duration)
        self.start(next_duration)

    def get_pressure_level(self) -> PressureLevel:
        if self._total_seconds == 0:
            return PressureLevel.CRITICAL

        ratio = self._remaining_seconds / self._total_seconds

        if ratio > PRESSURE_THRESHOLDS[PressureLevel.LOW]:
            return PressureLevel.LOW
        elif ratio > PRESSURE_THRESHOLDS[PressureLevel.MEDIUM]:
            return PressureLevel.MEDIUM
        elif ratio > PRESSURE_THRESHOLDS[PressureLevel.HIGH]:
            return PressureLevel.HIGH
        else:
            return PressureLevel.CRITICAL

    def get_progress_ratio(self) -> float:
        if self._total_seconds == 0:
            return 0.0
        return self._remaining_seconds / self._total_seconds


class ManualDeadlineTimer(Timer):
    def __init__(self, on_tick: Callable, on_complete: Callable):
        super().__init__(on_tick, on_complete)
        self._custom_deadline: Optional[datetime] = None

    def set_deadline(self, target_datetime: datetime):
        self._custom_deadline = target_datetime
        now = datetime.now()
        if target_datetime <= now:
            raise ValueError("Deadline must be in the future")

        total_secs = int((target_datetime - now).total_seconds())
        self.start(total_secs)

    def start(self, duration_seconds: int = POMODORO_WORK_DURATION):
        if self._custom_deadline:
            remaining = int((self._custom_deadline - datetime.now()).total_seconds())
            if remaining <= 0:
                self._custom_deadline = None
            else:
                self._total_seconds = remaining
                self._remaining_seconds = remaining
                self._deadline = self._custom_deadline
                self._running = True
                self._paused = False
                self._thread = threading.Thread(target=self._run, daemon=True)
                self._thread.start()
                return

        super().start(duration_seconds)
