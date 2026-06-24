import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import cv2
import fitz  # PyMuPDF

# Funciones
def start_camera():
    global cap, running
    cap = cv2.VideoCapture(0)
    running = True
    update_frame()

def update_frame():
    if running:
        ret, frame = cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            lbl_video.imgtk = imgtk
            lbl_video.configure(image=imgtk)
        lbl_video.after(10, update_frame)

def capture_image():
    if running:
        ret, frame = cap.read()
        if ret:
            cv2.imwrite("capture.jpg", frame)
            lbl_text.configure(text="Image Captured")

def stop_camera():
    global running
    running = False
    cap.release()
    lbl_video.configure(image='')

def open_pdf():
    file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    if file_path:
        show_pdf(file_path)

def show_pdf(file_path):
    doc = fitz.open(file_path)
    page = doc.load_page(0)
    pix = page.get_pixmap()
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    imgtk = ImageTk.PhotoImage(image=img)
    lbl_pdf.imgtk = imgtk
    lbl_pdf.configure(image=imgtk)

# Configuración de la interfaz
root = tk.Tk()
root.title("Interfaz de Cámara Web")
root.geometry("1000x700")

# Visualizador de la cámara web
lbl_video = ttk.Label(root)
lbl_video.place(x=10, y=10, width=660, height=480)

# Botones
btn_capture = ttk.Button(root, text="Capturar Imagen", command=capture_image)
btn_capture.place(x=680, y=10, width=150, height=30)

btn_stop = ttk.Button(root, text="Finalizar", command=stop_camera)
btn_stop.place(x=680, y=50, width=150, height=30)

# Visualizador de texto
lbl_text = ttk.Label(root, text="")
lbl_text.place(x=680, y=90, width=300, height=30)

# Visualizador de PDF
lbl_pdf = ttk.Label(root)
lbl_pdf.place(x=10, y=500, width=980, height=200)

# Botón para abrir PDF
btn_open_pdf = ttk.Button(root, text="Abrir PDF", command=open_pdf)
btn_open_pdf.place(x=680, y=130, width=150, height=30)

# Iniciar la cámara
start_camera()

root.mainloop()
