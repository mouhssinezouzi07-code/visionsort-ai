# VisionSort AI

AI-powered sorting system: a camera sees an object, a machine-learning model classifies it,
and a (first virtual, later real servo) robot arm sorts it into the right bin.

Built by Mouhssine, a mechatronics engineering student interested in AI,
computer vision, and robotics. This is a long-term portfolio project exploring
how machine learning and embedded control work together in a real system.

**Current status:** Level 1 in progress — Python + OpenCV webcam colour detection.

## Roadmap

- [ ] Level 1: Python + webcam, detect coloured objects (OpenCV)
- [ ] Level 2: Collect my own dataset, train a classifier (scikit-learn)
- [ ] Level 3: Virtual robot arm simulation that sorts what the camera sees
- [ ] Level 4: Real hardware — ESP32 + servo arm, serial commands from Python
- [ ] Level 5: Dashboard, logging, accuracy report, demo video
- [ ] Level 6: Active learning — low-confidence objects go to the reject bin, get labelled, join the dataset, and the model retrains and improves over time
- [ ] Level 7: Voice commands — talk to the robot, with whitelist-validated commands

Signature layers after the core works: active learning (low-confidence objects go
to the reject bin, get labelled, join the dataset, and the model retrains and
improves over time), then voice commands. Any AI assistant layer will never move
motors directly; validated classic code stays in control.

## Run (Level 1)

```bash
pip install -r requirements.txt
python src/level1_color_detect.py
```

Show a red, green, or blue object to the webcam. Press `q` to quit.

## Project structure

```text
src/level1_color_detect.py   Level 1 colour detection
data/                        Collected dataset images (kept local for now)
CHEATSHEET.md                Python patterns used so far
BUILD_LOG.md                 Dated progress, decisions, and failures
requirements.txt             Python dependencies
```
