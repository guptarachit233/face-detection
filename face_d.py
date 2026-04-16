import cv2

frontal_face = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

profile_face = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_profileface.xml'
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot access camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    frame = cv2.resize(frame, (640, 480))

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    gray = cv2.equalizeHist(gray)

    faces_frontal = frontal_face.detectMultiScale(gray, 1.2, 5)

    faces_profile = profile_face.detectMultiScale(gray, 1.2, 5)

    flipped_gray = cv2.flip(gray, 1)
    faces_profile_flipped = profile_face.detectMultiScale(flipped_gray, 1.2, 5)

    face_count = 0

    for (x, y, w, h) in faces_frontal:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        face_count += 1

    for (x, y, w, h) in faces_profile:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        face_count += 1

    for (x, y, w, h) in faces_profile_flipped:
        x_original = frame.shape[1] - x - w
        cv2.rectangle(frame, (x_original, y), (x_original+w, y+h), (0, 0, 255), 2)
        face_count += 1
    
    if face_count == 0:
        cv2.putText(frame,
                    "Face not visible / Covered",
                    (20, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2)

    cv2.putText(frame,
                f"Faces: {face_count}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 255),
                2)
    cv2.putText(frame,
                "Press Q to Quit",
                (400, 460),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2)
    cv2.imshow("Improved Haar Face Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()