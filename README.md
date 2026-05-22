# Simple Camera Application

A lightweight desktop camera application built with Python using **Tkinter** for the graphical user interface (GUI) and **OpenCV** for real-time video processing and capture.

## Features

* **Live Video Stream:** Real-time camera feed displayed inside a native GUI window.
* **Photo Capture:** Easily capture and save photos locally as `photo.png` with a single click.
* **Toggle Cameras:** Switch seamlessly between front and back (or multiple external) camera devices.
* **Safe Cleanup:** Automatic and safe release of camera resources upon closing the application.

---

## Prerequisites

Before running this application, ensure you have Python installed on your system. You will also need to install the required dependencies:

```bash
pip install opencv-python pillow
