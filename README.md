#Real-Time Face Tracking System (Python + OpenCV + Arduino)

A lightweight real-time face tracking system built using Python, OpenCV, and Arduino, capable of tracking a user’s face with ~80% accuracy by locking onto a stable point near the forehead region.
The project converts pixel coordinates into servo angles to drive a pan/tilt hardware setup.

🔧 Features

~80% face detection accuracy using Haar Cascade

Forehead-based tracking for stable and low-jitter movement

Real-time servo control (0°–180°)

Smoothened motion using weighted filtering

Flip-corrected camera feed for natural movement

Works on low-end webcams with optimized parameters

🛠 Tech Stack

Python

OpenCV

NumPy

PySerial

Arduino (Servo control)

🚀 What’s Next

Mediapipe-based face tracking

PID-based servo smoothing

Fully cloud-connected control module (IoT)

ML-based face stability predictor

