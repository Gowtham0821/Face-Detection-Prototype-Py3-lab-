import os
import datetime
import tkinter as tk
from tkinter import messagebox
import cv2
import pandas as pd
from email_validator import validate_email, EmailNotValidError
from PIL import Image, ImageTk
from deepface import DeepFace


class FaceRecognitionApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("2000x1124")
        self.root.title("Main Window")

        self.cap = None
        self.video_label = None
        self.ref_face_path = None
        self.current_face_path = None
        self.email_store = ""
        self.is_registration = False

        self.set_background(self.root)
        self.create_main_buttons()

    def set_background(self, window):
        try:
            img = Image.open("wallpapaer.jpg")
            img = img.resize((2000, 1124), Image.LANCZOS)
            self.bg_image = ImageTk.PhotoImage(img)
            bg_label = tk.Label(window, image=self.bg_image)
            bg_label.place(relwidth=1, relheight=1)
        except FileNotFoundError:
            print("Warning: Background image not found.")

    def create_main_buttons(self):
        create_btn = tk.Button(self.root, text="Create Account", width=30, bg="purple",
                               command=self.show_registration)
        create_btn.pack(pady=50)

        login_btn = tk.Button(self.root, text="Login", width=50, bg="purple",
                              command=self.show_login)
        login_btn.pack(pady=50)

    def show_registration(self):
        self.is_registration = True
        self.root.withdraw()
        self.create_registration_window()

    def show_login(self):
        self.is_registration = False
        self.root.withdraw()
        self.create_login_window()

    def create_registration_window(self):
        reg_window = tk.Toplevel(self.root)
        reg_window.geometry("2000x1124")
        reg_window.title("Create Account")
        self.set_background(reg_window)

        tk.Label(reg_window, text="Gmail", width=30, bg="blue").pack(pady=30)
        self.email_entry = tk.Entry(reg_window)
        self.email_entry.pack(pady=30)

        submit_btn = tk.Button(reg_window, text="Submit", width=30, bg="blue",
                               command=lambda: self.validate_email_and_proceed(reg_window))
        submit_btn.pack(pady=20)

    def create_login_window(self):
        login_window = tk.Toplevel(self.root)
        login_window.geometry("2000x1124")
        login_window.title("Login")
        self.set_background(login_window)

        tk.Label(login_window, text="Gmail", bg="purple", width=50).pack(pady=30)
        self.login_email_entry = tk.Entry(login_window)
        self.login_email_entry.pack(pady=30)

        submit_btn = tk.Button(login_window, text="Submit", bg="purple", width=50,
                               command=lambda: self.verify_email(login_window))
        submit_btn.pack(pady=20, side="bottom")

    def validate_email_and_proceed(self, window):
        email = self.email_entry.get().strip()
        try:
            validate_email(email)
            self.email_store = email
            window.destroy()
            self.show_face_capture()
        except EmailNotValidError:
            messagebox.showerror("Error", "Invalid Email ID")

    def verify_email(self, window):
        email = self.login_email_entry.get().strip()

        if not os.path.isfile("samp1.csv"):
            messagebox.showerror("Error", "No registered users found.")
            window.destroy()
            self.root.deiconify()
            return

        df = pd.read_csv("samp1.csv")
        if email not in df["Gmail"].values:
            messagebox.showerror("Error", "Email ID is not present")
            window.destroy()
            self.root.deiconify()
            return

        self.ref_face_path = df.loc[df["Gmail"] == email, "Face"].values[0]
        window.destroy()
        self.show_face_capture()

    def show_face_capture(self):
        face_window = tk.Toplevel(self.root)
        face_window.geometry("500x500")
        face_window.configure(bg="purple")
        face_window.title("Face Capture")

        tk.Button(face_window, text="Open Camera", font=('italic', 25), fg='black', width=20,
                  command=lambda: self.open_camera(face_window)).pack(pady=10)
        tk.Button(face_window, text="Capture", font=('italic', 25), fg='black', width=20,
                  command=self.capture_face).pack(pady=10)
        tk.Button(face_window, text="Close", font=('italic', 25), fg='black', width=25,
                  command=lambda: self.close_camera(face_window)).pack(pady=10)

    def open_camera(self, window):
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            messagebox.showerror("Error", "Could not open camera")
            return

        self.show_camera_feed(window)

    def show_camera_feed(self, window):
        ret, frame = self.cap.read()
        if ret:
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            cv2.imshow("Face Detection", frame)

        if cv2.getWindowProperty("Face Detection", cv2.WND_PROP_VISIBLE) >= 1:
            window.after(10, lambda: self.show_camera_feed(window))
        else:
            self.close_camera(window)

    def capture_face(self):
        if not self.cap or not self.cap.isOpened():
            messagebox.showerror("Error", "Camera is not open")
            return

        ret, frame = self.cap.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture image")
            return

        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        if len(faces) == 0:
            messagebox.showerror("Error", "No Face Detected")
            return

        os.makedirs("captured_faces", exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.current_face_path = f"captured_faces/face_{timestamp}.png"

        for i, (x, y, w, h) in enumerate(faces):
            face_img = frame[y:y + h, x:x + w]
            cv2.imwrite(self.current_face_path, face_img)
            break

        if self.is_registration:
            self.save_user_data()
            messagebox.showinfo("Success", "Registration successful!")
            self.root.deiconify()
        else:
            self.verify_face()

    def verify_face(self):
        try:
            if not os.path.exists(self.ref_face_path):
                messagebox.showerror("Error", "Reference face image not found")
                return
            result = DeepFace.verify(self.ref_face_path, self.current_face_path)
            if result["verified"]:
                messagebox.showinfo('Success', "Verified successfully")
            else:
                messagebox.showinfo("Error", "Verification Failed")
        except Exception as e:
            messagebox.showerror("Error", f"Verification failed: {str(e)}")
        finally:
            self.root.deiconify()

    def save_user_data(self):
        if self.email_store and self.current_face_path:
            data = {"Gmail": [self.email_store], "Face": [self.current_face_path]}
            df = pd.DataFrame(data)
            file_exists = os.path.isfile("samp1.csv")
            df.to_csv("samp1.csv", index=False, mode='a', header=not file_exists)

    def close_camera(self, window):
        if self.cap and self.cap.isOpened():
            self.cap.release()
        cv2.destroyAllWindows()
        window.destroy()
        if not self.is_registration:
            self.root.deiconify()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = FaceRecognitionApp(root)
    app.run()