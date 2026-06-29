# gta5-selfdriving
🚗 Self-driving software stack built from scratch using GTA 5 as a high-fidelity sim. Real-time lane perception, Stanley/PID control, and a GRU temporal model — all running on a single laptop.
# 🚗 GTA 5 Self-Driving AI

A lightweight self-driving system that watches the game screen, detects lanes in real time, and steers the car. Built to run on CPU / low-end GPUs (works on 2GB). Combines classic computer-vision control with a small neural network.

## ✨ Features
- **Screen Capture** — fast frame grab via `dxcam`, with `mss` fallback
- **Lane Perception** — Canny edges + polynomial fit → cross-track & heading error
- **Control** — Stanley steering controller + PID throttle
- **Neural Net** — tiny GRU trained on 5-frame windows for smoother steering
- **Fusion** — GRU + Stanley blended for stability
- **Output** — vJoy analog gamepad (auto prints if vJoy missing)

## 📦 Setup
```bash
git clone https://github.com/Amara-ch/gta5-selfdriving.git
cd gta5-selfdriving
pip install -r requirements.txt
```

## 🚀 Usage
```bash
python tools/record.py   # 1. drive manually, log frames + steering
python src/train.py      # 2. train GRU -> model.pt
python src/main.py       # 3. self-drive (ESC to quit)
```

## ⚙️ Config
Edit `config.yaml` to set the capture region (game window) and tune control gains.

## 🗂️ Structure
| Path | Role |
|------|------|
| `src/capture.py` | grab screen frames |
| `src/perception.py` | detect lanes, compute error |
| `src/control.py` | Stanley + PID |
| `src/model.py` | GRU network |
| `src/main.py` | live driving loop |
| `tools/record.py` | data recorder |

## 🎮 Test without GTA 5
No game? Play any dashcam/highway video fullscreen, set the region to your screen, and run `main.py` — it detects lanes the same way.

## 🛠️ Requirements
Python 3.10+ • PyTorch • vJoy (optional) • runs on 2GB GPU