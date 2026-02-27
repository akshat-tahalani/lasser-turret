import cv2
import serial
import time
import numpy as np

# ---------------------------------------------------
# SERIAL
# ---------------------------------------------------
PORT = "COM8"
BAUD = 9600

try:
    arduino = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)
    print("Connected to Arduino.")
    connected = True
except:
    print("Arduino not found!")
    connected = False


# ---------------------------------------------------
# CAMERA
# ---------------------------------------------------
cam = cv2.VideoCapture(0)
if not cam.isOpened():
    print("Camera error")
    exit()

ret, frame = cam.read()
FRAME_H, FRAME_W = frame.shape[:2]

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

print("Tracking Started...\n")

# ---------------------------------------------------
# LIGHT SMOOTHING (works always)
# ---------------------------------------------------
alpha = 0.35  # 0.2–0.4 is ideal
smooth_x = FRAME_W // 2
smooth_y = FRAME_H // 2

while True:
    ret, frame = cam.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.25, 6)

    if len(faces) > 0:
        x, y, w, h = faces[0]

        cx = x + w // 2
        cy = y + int(h * 0.35)  # forehead

        # ⭐ Light smoothing (never blocks movement)
        smooth_x = int(smooth_x * (1 - alpha) + cx * alpha)
        smooth_y = int(smooth_y * (1 - alpha) + cy * alpha)

        # Map to servo
        servo_x = int((smooth_x / FRAME_W) * 180)
        servo_y = int((smooth_y / FRAME_H) * 180)

        servo_x = max(0, min(180, servo_x))
        servo_y = max(0, min(180, servo_y))

        if connected:
            arduino.write(f"X{servo_x}\n".encode())
            arduino.write(f"Y{servo_y}\n".encode())

        # Draw tracking dot
        cv2.circle(frame, (smooth_x, smooth_y), 7, (0, 0, 255), -1)

        cv2.putText(frame, f"X:{servo_x} Y:{servo_y}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (255, 255, 255), 2)

    cv2.imshow("Face Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
if connected:
    arduino.close()
