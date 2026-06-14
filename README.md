# Computer Vision Model Error Analyzer & Visual Debugger

This project implements a lightweight **Model Error Analysis & Visual Debugging Pipeline** from scratch using Python and OpenCV. It automates model auditing by physically isolating erroneous prediction frames into distinct runtime categories and logging environmental failure triggers.

## 🧠 Architectural Insights & Error Sorter
In standard machine learning production pipelines, aggregate metrics like mAP mask granular edge-case failures. This engine introduces deterministic behavioral debugging:
* **Physical Error Isolation (`image_sorter.py`):** Automatically intercepts test inferences, routing False Positives (FP - False Alarms) and False Negatives (FN - Missed Targets) into separate disk directories for structural review.
* **Environmental Metadata Tagging:** Tracks and correlates failures against specific industrial scene constraints (e.g., Low-light, Motion Blur, Scale variances, and Partial Occlusions).
* **Actionable Telemetry Report:** Computes structural strengths and weaknesses, generating targeted augmentation directives (e.g., deploying Mosaic Augmentation for partial occlusions).

## 🛠️ Tech Stack
* Python 3
* OpenCV (cv2)
* NumPy

## 📦 Installation & Usage
```bash
python3 main.py