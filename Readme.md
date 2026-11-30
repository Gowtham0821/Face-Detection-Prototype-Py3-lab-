# Face Recognition-Based Login System

A Python-based biometric authentication application that combines face detection and face verification to provide an additional layer of identity verification during user login.

## Overview

This project implements a desktop-based face recognition login system using OpenCV and DeepFace. Users can register with their Gmail address and capture their facial image through a webcam. During subsequent login attempts, the system compares the newly captured face with the previously registered facial image to verify the user's identity.

The application provides a simple graphical interface using Tkinter and stores registration details in a CSV file.

## Features

- **User Registration:** Register users using Gmail addresses.
- **Email Validation:** Validate email addresses before registration.
- **Real-Time Face Detection:** Detect faces using OpenCV's Haar Cascade classifier.
- **Face Capture:** Capture facial images through a webcam.
- **Face Verification:** Compare registered and newly captured facial images using DeepFace.
- **Login Authentication:** Verify users through email and facial recognition.
- **Data Storage:** Store registered email addresses and facial image paths using Pandas and CSV.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenCV | Face detection and webcam integration |
| DeepFace | Facial verification |
| Tkinter | Graphical user interface |
| Pandas | User data management |
| Pillow | Image processing and GUI integration |
| Email Validator | Email address validation |

## System Workflow

### 1. User Registration
1. User selects Create Account.
2. Enters a Gmail address.
3. Email address is validated.
4. Webcam captures the user's face.
5. Facial image is stored locally.
6. Email and image path are saved in `samp1.csv`.

### 2. User Login
1. User selects Login.
2. Enters the registered Gmail address.
3. System checks the registered email in the CSV file.
4. Webcam captures a new facial image.
5. DeepFace compares the captured image with the registered image.
6. Access is granted or denied based on the verification result.

## Project Structure

```text
Face-Recognition-System/
│
├── main.py
├── samp1.csv
├── wallpapaer.jpg
│
├── captured_faces/
│   ├── face_*.png
│
└── README.md
```

*Note: `samp1.csv`, the background image and captured face images are generated or supplied at runtime. Do not commit personal biometric images or user data to a public repository.*

## Installation

### Prerequisites
- Python 3.9+
- Working webcam
- Windows / Linux

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Face-Recognition-System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install opencv-python pandas email-validator Pillow deepface
```

### 4. Run the Application

```bash
python main.py
```

## Face Verification

The project uses the DeepFace verification functionality:

```python
result = DeepFace.verify(
    self.ref_face_path,
    self.current_face_path
)
```

The verification result determines whether the captured face matches the registered facial image.

## Future Enhancements

- Implement facial liveness detection to reduce photo-based spoofing.
- Introduce secure biometric data storage.
- Replace CSV storage with a relational database.
- Improve camera integration directly within the Tkinter interface.
- Implement secure session management.
- Add multi-user authentication and account management.

## Security Considerations

This project is an educational prototype demonstrating face detection and biometric verification. It is not intended for production authentication without additional security measures.

The current implementation does not include liveness detection, encrypted biometric storage or protection against presentation attacks.

## Author

**Gowtham**

GitHub: [@Gowtham0821](https://github.com/Gowtham0821)

---

*Built using Python, OpenCV and DeepFace.*
