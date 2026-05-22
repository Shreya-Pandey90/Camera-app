import cv2
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

class CameraApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Simple Camera App")
        self.master.geometry("640x480")

        self.video_source = 0  # Default to back camera
        self.vid = cv2.VideoCapture(self.video_source)

        if not self.vid.isOpened():
            messagebox.showerror("Camera Error", "Could not open camera.")
            self.master.destroy()
            return

        self.canvas = tk.Canvas(master, width=640, height=480)
        self.canvas.pack()

        self.btn_take_photo = tk.Button(master, text="Take Photo", command=self.take_photo)
        self.btn_take_photo.pack()

        self.btn_switch_camera = tk.Button(master, text="Switch Camera", command=self.switch_camera)
        self.btn_switch_camera.pack()

        self.update()
        self.master.protocol("WM_DELETE_WINDOW", self.on_closing)

    def update(self):
        ret, frame = self.vid.read()
        if ret:
            # Convert the frame to RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            # Convert to Image
            self.photo = ImageTk.PhotoImage(image=Image.fromarray(frame))
            self.canvas.create_image(0, 0, image=self.photo, anchor=tk.NW)
        self.master.after(10, self.update)

    def take_photo(self):
        ret, frame = self.vid.read()
        if ret:
            filename = "photo.png"
            cv2.imwrite(filename, frame)
            messagebox.showinfo("Photo Taken", f"Photo saved as {filename}")
        else:
            messagebox.showerror("Capture Error", "Could not capture photo.")

    def switch_camera(self):
        self.video_source = 1 if self.video_source == 0 else 0
        self.vid.release()
        self.vid = cv2.VideoCapture(self.video_source)

        if not self.vid.isOpened():
            messagebox.showerror("Camera Error", "Could not open camera.")
            self.master.destroy()
            return

    def on_closing(self):
        self.vid.release()
        self.master.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CameraApp(root)
    root.mainloop()