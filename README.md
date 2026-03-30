# 😷 Face Mask Detection with Arduino

## 📌 Overview

This project implements a **real-time face mask detection system** using **Deep Learning and Arduino integration**. It detects whether a person is wearing a mask and triggers an alert system using Arduino hardware.

The system combines **computer vision (OpenCV)** with a **trained CNN model** and communicates with Arduino for real-world actions.

---

## 🚀 Features

* Real-time face detection using OpenCV
* Mask / No-Mask classification using Deep Learning model
* Arduino-based alert system (e.g., buzzer/LED)
* Lightweight and cost-effective implementation
* Easy to deploy and modify

---

## 🛠️ Tech Stack

* Python
* OpenCV
* TensorFlow / Keras
* NumPy
* Arduino (Embedded C)

---

## 📂 Project Structure

```
Face_Mask_Detection_with_Arduino/
│
├── face_detector/              # Pre-trained face detection model
├── sketch_mar10a/              # Arduino code (.ino file)
├── main.py                     # Main detection script
├── mask_detector.h5            # Trained ML model
├── requirements.txt            # Python dependencies
├── README.md
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/Tathagata2022/Face_Mask_Detection_with_Arduino.git
cd Face_Mask_Detection_with_Arduino
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv mask_env
source mask_env/bin/activate      # Linux/Mac
mask_env\Scripts\activate         # Windows
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Run the Project

```
python main.py
```

---

## 🔌 Arduino Setup

* Open Arduino IDE
* Upload `sketch_mar10a.ino` to Arduino board
* Connect components (LED/Buzzer) properly
* Ensure serial communication with system

---

## 📦 Requirements

All required Python libraries are listed in `requirements.txt`.

---

## 📸 How It Works

1. Webcam captures live video
2. Face detection model detects faces
3. ML model classifies mask/no-mask
4. Arduino triggers alert if no mask detected

---

## ⚠️ Notes

* Ensure all model files are present (`.h5`, `.caffemodel`)
* Check correct file paths in `main.py`
* Works best with a webcam
* Hardware setup is required for full functionality

---

## 🔮 Future Improvements

* Deploy on Raspberry Pi
* Add IoT dashboard for monitoring
* Improve model accuracy
* Add face recognition

---

## 👨‍💻 Author

**Tathagata Mandal**

---

## ⭐ Acknowledgement

This project is developed for educational and practical implementation of AI + Embedded Systems.

---

## 📜 License

This project is open-source and free to use for educational purposes.

