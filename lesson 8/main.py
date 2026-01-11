import cv2
import os

# Use OpenCV's built-in haarcascade path
haar_file = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(haar_file)

# Folder settings
datasets = "datasets"
sub_data = "aurna"

path = os.path.join(datasets, sub_data)
os.makedirs(path, exist_ok=True)

(width, height) = (130, 100)

# Use the most reliable camera backend on Windows
webcam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not webcam.isOpened():
    print("Camera could not be opened!")
    exit()

count = 1

while count <= 30:
    ret, frame = webcam.read()

    if not ret:
        print("Cannot read frame from camera!")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 4)
    
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        face = gray[y:y + h, x:x + w]
        face_resized = cv2.resize(face, (width, height))
        cv2.imwrite(f"{path}/{count}.png", face_resized)
        count += 1

    cv2.imshow("Face Capture", frame)

    if cv2.waitKey(10) == 27:
        break

webcam.release()
cv2.destroyAllWindows()