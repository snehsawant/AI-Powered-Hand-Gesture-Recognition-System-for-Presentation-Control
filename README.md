# 🤖 AI-Powered Hand Gesture Recognition System for Presentation Control

Control your **Google Slides presentations** using real-time **hand gestures** through your laptop camera. This project leverages **Computer Vision** and **AI** to provide a touchless presentation experience using **OpenCV**, **MediaPipe**, and **PyAutoGUI**.

---

## 🚀 Features

- ✅ Touchless presentation control using hand gestures
- ✅ Real-time hand tracking with MediaPipe
- ✅ Works directly with a laptop webcam
- ✅ No additional hardware required
- ✅ Beginner-friendly Computer Vision & AI project

---

## 🧠 Gesture Controls

| Gesture | Action |
|----------|--------|
| ✋ Open Palm | Next Slide |
| 🤟 Three Fingers | Previous Slide |
| ✌️ Two Fingers | Start Slideshow |
| ✊ Closed Fist | Exit Slideshow |

---

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- PyAutoGUI

---

## 📦 Installation

### Step 1: Verify Python Installation

```bash
python --version
```

> **Note:** On Linux and macOS, use `python3` instead of `python` if required.

### Step 2: Clone the Repository

```bash
git clone https://github.com/snehsawant/AI-Powered-Hand-Gesture-Recognition-System-for-Presentation-Control.git

cd AI-Powered-Hand-Gesture-Recognition-System-for-Presentation-Control
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Download the Hand Landmarker Model

```bash
python setup_models.py
```

### Step 5: Run the Application

```bash
python main.py
```

---

## 🎯 How to Use

1. Open **Google Slides** in your browser.
2. Start the slideshow.
3. Run the application.
4. Show the supported hand gestures in front of the webcam.
5. Control your presentation hands-free.

---

## 📂 Project Structure

```text
AI-Powered-Hand-Gesture-Recognition-System-for-Presentation-Control/
│
├── .gitignore
├── LICENSE
├── README.md
├── main.py
├── requirements.txt
├── setup_models.py
├── models/
│   └── hand_landmarker.task
└── tests/
```

---

## 🧩 How It Works

```
Webcam
   │
   ▼
OpenCV
   │
   ▼
MediaPipe Hand Tracking
   │
   ▼
Gesture Recognition
   │
   ▼
PyAutoGUI
   │
   ▼
Google Slides Control
```

---

## 💻 macOS Permissions

For keyboard automation to work on macOS, enable the following permissions:

- Accessibility
- Input Monitoring

Allow access for:

- Terminal
- VS Code
- PyCharm

---

## 🔮 Future Improvements

- Swipe gesture recognition
- Gesture-based laser pointer
- Volume control
- Zoom gestures
- Custom gesture mapping
- Multi-hand support

---

## 🎓 Learning Outcomes

This project demonstrates practical knowledge of:

- Computer Vision
- Hand Gesture Recognition
- Human-Computer Interaction (HCI)
- Real-Time Video Processing
- Python Automation
- MediaPipe Framework

---

## 📸 Demo

> Add screenshots or a GIF of the application here.

---

## ⚠️ Notes

- Ensure good lighting conditions.
- Keep your hand clearly visible to the webcam.
- Avoid cluttered backgrounds.
- Maintain a moderate distance from the camera for better accuracy.

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**Sneh Sawant**

Artificial Intelligence & Data Science Engineering Student

⭐ If you found this project useful, consider starring the repository.
