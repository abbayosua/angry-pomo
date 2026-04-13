import ctypes
import tkinter as tk
from datetime import datetime, timedelta
from tkinter import simpledialog

import customtkinter as ctk

from config import (
    BASE_OPACITY,
    FONT_BASE_SIZE,
    FONT_MAX_SIZE,
    PRESSURE_COLORS,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    WINDOW_WIDTH,
    PressureLevel,
)
from timer import ManualDeadlineTimer, Timer


class SettingsWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Settings")
        self.geometry("300x250")
        self.resizable(False, False)
        self.grab_set()

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        frame = ctk.CTkFrame(self, fg_color="transparent")
        frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        frame.grid_columnconfigure(1, weight=1)

        opacity_label = ctk.CTkLabel(frame, text="Window Opacity:")
        opacity_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.opacity_slider = ctk.CTkSlider(frame, from_=0.1, to=1.0, number_of_steps=9)
        self.opacity_slider.set(parent.current_opacity)
        self.opacity_slider.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.opacity_slider.configure(command=self.update_opacity)

        self.opacity_value = ctk.CTkLabel(frame, text=f"{int(parent.current_opacity * 100)}%")
        self.opacity_value.grid(row=0, column=2, padx=5, pady=10)

        titlebar_label = ctk.CTkLabel(frame, text="Show Title Bar:")
        titlebar_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.titlebar_var = tk.BooleanVar(value=parent.show_titlebar)
        self.titlebar_switch = ctk.CTkSwitch(frame, text="", variable=self.titlebar_var, command=self.toggle_titlebar)
        self.titlebar_switch.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        close_btn = ctk.CTkButton(self, text="Close", command=self.destroy)
        close_btn.grid(row=1, column=0, pady=(0, 20))

    def update_opacity(self, value):
        self.parent.current_opacity = value
        self.parent.attributes("-alpha", value)
        self.opacity_value.configure(text=f"{int(value * 100)}%")

    def toggle_titlebar(self):
        self.parent.show_titlebar = self.titlebar_var.get()
        self.parent.overrideredirect(not self.titlebar_var.get())


class PomodoroGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.current_opacity = BASE_OPACITY
        self.show_titlebar = True
        self.timer_mode = "pomodoro"
        self.timer: Timer | ManualDeadlineTimer = None

        self.configure_window()
        self.create_widgets()
        self.create_context_menu()
        self.setup_drag()

        self.init_timer()

    def setup_drag(self):
        self._drag_offset_x = 0
        self._drag_offset_y = 0
        self._dragging = False

        def on_press(event):
            self._dragging = True
            self._drag_offset_x = event.x
            self._drag_offset_y = event.y

        def on_drag(event):
            if self._dragging:
                x = self.winfo_x() - self._drag_offset_x + event.x
                y = self.winfo_y() - self._drag_offset_y + event.y
                self.geometry(f"+{x}+{y}")

        def on_release(event):
            self._dragging = False

        self.bind("<Button-1>", on_press)
        self.bind("<B1-Motion>", on_drag)
        self.bind("<ButtonRelease-1>", on_release)

        self.timer_display.bind("<Button-1>", on_press, add="+")
        self.timer_display.bind("<B1-Motion>", on_drag, add="+")
        self.timer_display.bind("<ButtonRelease-1>", on_release, add="+")

        self.phase_label.bind("<Button-1>", on_press, add="+")
        self.phase_label.bind("<B1-Motion>", on_drag, add="+")
        self.phase_label.bind("<ButtonRelease-1>", on_release, add="+")

        self.sessions_label.bind("<Button-1>", on_press, add="+")
        self.sessions_label.bind("<B1-Motion>", on_drag, add="+")
        self.sessions_label.bind("<ButtonRelease-1>", on_release, add="+")

    def configure_window(self):
        self.title(WINDOW_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.resizable(False, False)
        self.attributes("-alpha", self.current_opacity)
        self.attributes("-topmost", True)
        self.configure(bg="black")

        self.bind("<Button-3>", self.show_context_menu)

    def create_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.timer_display = ctk.CTkLabel(
            self,
            text="00:00:00",
            font=("Consolas", FONT_BASE_SIZE, "bold"),
            text_color=PRESSURE_COLORS[PressureLevel.LOW],
            bg_color="black",
        )
        self.timer_display.grid(row=0, column=0, pady=(15, 0), sticky="nsew")

        self.phase_label = ctk.CTkLabel(
            self,
            text="WORK",
            font=("Consolas", 16),
            text_color="gray",
            bg_color="black",
        )
        self.phase_label.grid(row=1, column=0, sticky="nsew")

        self.sessions_label = ctk.CTkLabel(
            self,
            text="Sessions: 0",
            font=("Consolas", 12),
            text_color="gray",
            bg_color="black",
        )
        self.sessions_label.grid(row=2, column=0, pady=(0, 10), sticky="nsew")

        button_frame = ctk.CTkFrame(self, fg_color="black")
        button_frame.grid(row=3, column=0, pady=(0, 5), sticky="nsew")
        button_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.start_btn = ctk.CTkButton(
            button_frame, text="▶", width=50, height=30,
            command=self.start_pomodoro, font=("Consolas", 14)
        )
        self.start_btn.grid(row=0, column=0, padx=5)

        self.pause_btn = ctk.CTkButton(
            button_frame, text="⏸", width=50, height=30,
            command=self.pause_resume, font=("Consolas", 14)
        )
        self.pause_btn.grid(row=0, column=1, padx=5)

        self.stop_btn = ctk.CTkButton(
            button_frame, text="⏹", width=50, height=30,
            command=self.stop_timer, font=("Consolas", 14)
        )
        self.stop_btn.grid(row=0, column=2, padx=5)

    def create_context_menu(self):
        self.context_menu = tk.Menu(self, tearoff=0, bg="black", fg="white")
        self.context_menu.add_command(label="Set Deadline", command=self.set_deadline)
        self.context_menu.add_command(label="Settings", command=self.open_settings)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Quit", command=self.quit)

    def open_settings(self):
        if not hasattr(self, "settings_window") or not self.settings_window.winfo_exists():
            self.settings_window = SettingsWindow(self)
        else:
            self.settings_window.focus()

    def show_context_menu(self, event):
        self.context_menu.tk_popup(event.x_root, event.y_root)

    def init_timer(self):
        self.timer = ManualDeadlineTimer(on_tick=self.on_timer_tick, on_complete=self.on_timer_complete)
        self.after(500, self.start_pomodoro)

    def on_timer_tick(self, remaining: int, pressure: PressureLevel, opacity: float):
        time_str = self.format_time(remaining)
        self.timer_display.configure(text=time_str, text_color=PRESSURE_COLORS[pressure])

        font_size = int(FONT_BASE_SIZE + (FONT_MAX_SIZE - FONT_BASE_SIZE) * (1 - (remaining / max(self.timer.total_seconds, 1))))
        self.timer_display.configure(font=("Consolas", font_size, "bold"))

        pressure_base = 0.3
        pressure_range = 0.6
        effective = pressure_base + pressure_range * (1 - remaining / max(self.timer.total_seconds, 1))
        final_opacity = max(self.current_opacity, effective)
        self.attributes("-alpha", final_opacity)
        self.update_idletasks()

    def on_timer_complete(self, phase: str, next_duration: int):
        self.phase_label.configure(text=phase.upper())
        self.sessions_label.configure(text=f"Sessions: {self.timer.sessions_completed}")

        try:
            import winsound
            winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        except Exception:
            pass

    def start_pomodoro(self):
        if self.timer and not self.timer.is_running:
            self.timer._current_phase = "work"
            self.timer._sessions_completed = 0
            self.timer.start()
            self.phase_label.configure(text="WORK")

    def set_deadline(self):
        try:
            hours = simpledialog.askinteger("Set Deadline", "Hours:", initialvalue=1, minvalue=0, maxvalue=24)
            if hours is None:
                return
            minutes = simpledialog.askinteger("Set Deadline", "Minutes:", initialvalue=0, minvalue=0, maxvalue=59)
            if minutes is None:
                return

            target = datetime.now() + timedelta(hours=hours or 0, minutes=minutes or 0)
            if self.timer:
                self.timer._custom_deadline = None
                self.timer._current_phase = "work"
                self.timer.set_deadline(target)
                self.phase_label.configure(text="DEADLINE")
        except Exception as e:
            print(f"Error setting deadline: {e}")

    def pause_resume(self):
        if self.timer:
            if self.timer.is_running:
                self.timer.pause()
            elif self.timer.is_paused:
                self.timer.resume()

    def stop_timer(self):
        if self.timer:
            self.timer.stop()
            self.timer_display.configure(text="00:00:00")
            self.phase_label.configure(text="STOPPED")
            self.attributes("-alpha", self.current_opacity)

    def format_time(self, seconds: int) -> str:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"

    def quit(self):
        if self.timer:
            self.timer.stop()
        self.destroy()
