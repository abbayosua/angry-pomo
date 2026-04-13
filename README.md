# 🔥 Angry Pomo - Pressure-Based Deadline Pomodoro Timer

A transparent, always-on-top Pomodoro timer that **pushes you to work faster** as deadlines approach. Built with Python and CustomTkinter.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-orange.svg)

## ✨ Features

### 🎯 Pressure System
- **Visual urgency** that escalates as time runs out:
  - 🟢 **Green** → 🟡 **Yellow** → 🟠 **Orange** → 🔴 **Red** as deadline approaches
  - **Font grows larger** when time is critical (28px → 48px)
  - **Window opacity increases** under pressure (can't ignore it)

### 🖥️ Transparent Always-On-Top
- Hovers over your workspace like FreeMter/BWMeter
- Adjustable opacity (10% - 100%)
- Draggable to any screen position
- Optional title bar (hide for minimal look)

### ⏱️ Pomodoro Cycles
- **25 min work** / **5 min break** (standard)
- **15 min long break** after 4 sessions
- **Custom deadline mode** - set your own target time
- Sound alerts when sessions complete

### 🎛️ Controls
- **Right-click menu** for settings and deadline input
- **On-screen buttons**: ▶ Start, ⏸ Pause, ⏹ Stop
- **Settings dialog**: Opacity slider + title bar toggle

## 📸 Screenshots

> Minimal transparent timer overlaying your workspace with escalating visual pressure.

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- Windows (for transparency and always-on-top features)

### Setup

```bash
# Clone the repository
git clone https://github.com/abbayosua/angry-pomo.git
cd angry-pomo

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

## 💡 Usage

### Start a Pomodoro Session
1. Launch the app - timer starts automatically
2. Default: 25-minute work session
3. Timer auto-cycles to 5-minute break, then next work session

### Set Custom Deadline
1. **Right-click** the timer window
2. Select **"Set Deadline"**
3. Enter hours and minutes until your deadline
4. Timer counts down with pressure system

### Adjust Settings
1. **Right-click** the timer window
2. Select **"Settings"**
3. Adjust:
   - **Opacity slider** (10% - 100%)
   - **Show/Hide title bar**
4. Changes apply immediately

### Move the Window
- **Click and drag** on:
  - Timer display
  - Phase label (WORK/BREAK)
  - Sessions counter
  - Window background
- Buttons and controls remain clickable

## 🎨 Pressure Levels

| Level | Time Remaining | Color | Opacity | Font Size |
|-------|---------------|-------|---------|-----------|
| **Low** | > 50% | 🟢 Green | 30% | 28px |
| **Medium** | 25% - 50% | 🟡 Yellow | 50% | 38px |
| **High** | 10% - 25% | 🟠 Orange | 70% | 44px |
| **Critical** | < 10% | 🔴 Red | 90% | 48px |

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Timer durations (in seconds)
POMODORO_WORK_DURATION = 25 * 60
POMODORO_BREAK_DURATION = 5 * 60
LONG_BREAK_DURATION = 15 * 60
SESSIONS_BEFORE_LONG_BREAK = 4

# Window settings
WINDOW_WIDTH = 320
WINDOW_HEIGHT = 180
BASE_OPACITY = 0.3

# Colors
COLOR_GREEN = "#00FF88"
COLOR_YELLOW = "#FFD700"
COLOR_ORANGE = "#FF6B35"
COLOR_RED = "#FF0040"
```

## 🏗️ Project Structure

```
angry-pomo/
├── main.py           # App entry point
├── config.py         # Configuration (colors, opacity, durations)
├── timer.py          # Timer logic + pressure calculations
├── gui.py            # CustomTkinter transparent window + UI
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## 🛠️ Tech Stack

- **Python 3.10+** - Core language
- **CustomTkinter** - Modern UI framework
- **pywin32** - Windows API for transparency and always-on-top
- **threading** - Non-blocking timer updates
- **winsound** - System sound alerts

## 📝 License

MIT License - see LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 💭 Why "Angry Pomo"?

Because deadlines should make you a little uncomfortable. The angrier the timer, the faster you work. 🔥

---

**Made with 🔥 for developers who work best under pressure**
