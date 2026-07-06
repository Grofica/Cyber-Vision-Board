# Cyber Vision Board & Focus Core

This is a dynamic, memory-cached vision board engine built in Python using `Tkinter` and `Pillow`. It serves as a visual compass and a focus anchor during long coding and study sessions.

Instead of keeping static images or heavy desktop wallpapers, this application fetches real-time motivation from a curated public Pinterest board via an RSS feed, caches it into RAM, and scales images to full screen using advanced `LANCZOS` antialiasing for maximum sharpness.

---

## Current Target Metrics (The "Why")

Before compiling code, remember the system constraints and targets for Q3 2026:

*   **🏃 Enduro Level:** Run a consistent **10K distance** before September.
*   **💪 Physical State:** Maintain strict discipline, hit the gym, and reach **58 kg**.
*   **⚡ Cyber & Hardware:** Master PCB design, build a custom cyberdeck, and expand knowledge in Cyber Security & Biological Data Processing.
*   **🎓 Academic Engine:** Pass the remaining IT exams, finish databases, and crush the semester.

---

## 🛠️ Tech Stack & Architecture

*   **Language:** Python 3.x
*   **UI Engine:** Tkinter (Fully responsive fullscreen implementation)
*   **Data Ingestion:** `feedparser` (Parsing public Pinterest RSS pipelines)
*   **Image Processing:** `Pillow` (On-the-fly dynamic upscaling & aspect ratio calculations)
*   **Storage Impact:** 0MB footprint. Images are streamed directly into volatile RAM memory as bytes and wiped clean on exit.

---

##  Quick Start / Deployment

### 1. Requirements Allocation
Install the required dependencies inside your virtual environment (`.venv`):
```bash
pip install pillow feedparser requests
```

## 2. Configuration Layer
Open `interactive_vision_board.py` and modify the config constants with your credentials:

```python
PINTEREST_USERNAME = "your_username"
PINTEREST_BOARD = "your-board-name"
INTERVAL_MENJANJA = 5000  # Default rotation speed (ms)
```
## 3. Controls
* **Left Mouse Click:** Force manual trigger / Fetch next random image.
* **Escape (ESC):** Terminate fullscreen mode / System override.
