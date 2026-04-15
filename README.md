# 👤 Face Detection System (Python)

A real-time face detection system built using Python and OpenCV. This project detects human faces from a webcam feed using a pre-trained Haar Cascade classifier.

---

## 🚀 Features

* Real-time face detection using webcam
* Detects multiple faces simultaneously
* Draws bounding boxes around detected faces
* Lightweight and fast detection
* Easy to run and user-friendly

---

## 🛠️ Tech Stack

* Python
* OpenCV
* Haar Cascade Classifier

---

## 📂 Project Structure

face_detection/
│── face_detect.py
│── haarcascade_frontalface_default.xml
│── README.md


---

## ⚙️ How It Works

* The system uses OpenCV’s pre-trained Haar Cascade model for face detection.
* Webcam video is captured frame-by-frame.
* Each frame is converted to grayscale for better performance.
* The classifier detects faces in the frame.
* Bounding boxes are drawn around detected faces.

---

## ▶️ How to Run

### Step 1: Clone the repository

id="lh94n8"
git clone https://github.com/your-username/face-detection.git
cd face-detection


### Step 2: Install dependencies

id="rxu3kx"
pip install opencv-python


### Step 3: Run the program

id="9d2n0u"
python face_detect.py


---

## 💡 Example Output

* Webcam window opens
* Faces are detected in real-time
* Rectangles appear around faces

---

## 🔮 Future Improvements

* Face recognition (identify specific people)
* Face mask detection
* Emotion detection
* Save detected face images

---
