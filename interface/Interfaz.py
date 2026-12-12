import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import os
import datetime
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import tensorflow as tf
import cv2
import numpy as np
import informe

#path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\modelo con img originales.h5" #Modelo con imagenes originales 
#path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\modelo con img histograma.h5" #Modelo con imagenes histograma
#path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\modelo con img histograma y sobel.h5" #Modelo con imagenes histograma y sobel
#path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\modelo con img histograma y canny.h5" #Modelo con imagenes histograma y canny
path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\modelo con img histograma y canny sigma3.h5" #Modelo con imagenes histograma y canny sigma3

loaded_model = tf.keras.models.load_model(path)
predicted_class = ""

class CameraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Camera App")
        
        # Lista para almacenar índices de cámaras disponibles
        camaras_detectadas = []
        #convierte los elementos de una lista en string 
        def convertir_lista_a_strings(lista):
            return [str(elemento) for elemento in lista]
        
        # Probar los primeros 10 índices de cámara
        for i in range(10):
            cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)  # Usar CAP_DSHOW en Windows para evitar errores
            if cap is not None and cap.isOpened():
                camaras_detectadas.append(i)
                cap.release()  # Liberar la cámara

        #camaras_detectadas = convertir_lista_a_strings(camaras_detectadas)
        print(camaras_detectadas[len(camaras_detectadas)-1])

        self.cap = cv2.VideoCapture(0)
        
        # Configuración de la cuadrícula
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=2)
        self.root.grid_columnconfigure(1, weight=1)

        # Botones de captura y finalizar
        self.capture_button = ttk.Button(self.root, text="Captura", command=self.capture_image)
        self.capture_button.grid(row=0, column=1, padx=10, pady=10, sticky="nw")
        
        self.finish_button = ttk.Button(self.root, text="Finalizar", command=self.finish_process)
        self.finish_button.grid(row=0, column=2, padx=10, pady=10, sticky="nw")
        
        # Visualizador de cámara web
        self.camera_frame = ttk.Label(self.root)
        self.camera_frame.grid(row=1, column=0, rowspan=2, padx=10, pady=10, sticky="nsew")
        
        # Área de texto para resultados
        self.result_text = tk.Text(self.root, height=5, width=30)
        self.result_text.grid(row=1, column=1, columnspan=2, padx=10, pady=10, sticky="n")
        
        # Visualizador de PDF (placeholder)
        self.pdf_frame = ttk.Label(self.root, text="Visualizador de PDF")
        self.pdf_frame.grid(row=2, column=1, columnspan=2, padx=10, pady=10, sticky="nsew")
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        self.update_camera_frame()
    
    def update_camera_frame(self):
        ret, frame = self.cap.read()
        if ret:
            self.current_frame = frame
            cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
            img = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(image=img)
            self.camera_frame.imgtk = imgtk
            self.camera_frame.configure(image=imgtk)
        self.root.after(10, self.update_camera_frame)
    
    def capture_image(self):
        self.captured_image = self.current_frame
        path_image = "captured_image.jpg"
        cv2.imwrite(path_image, self.captured_image)
        self.result_text.insert(tk.END, "Imagen capturada.\n")
        self.predict_image(path_image)
        
    
    def finish_process(self):
        now = datetime.datetime.now()
        folder_path = f"C:/Users/susal/Desktop/{now.strftime('%B')}/{now.strftime('%d')}/"
        os.makedirs(folder_path, exist_ok=True)
        file_path = os.path.join(folder_path, f"Informe de resultados_{now.strftime('%Y_%m_%d_%H_%m_%s')}.docx")
        
        predicted_class = self.predict_image()

        self.crear_informe("Cliente Ejemplo", "Dirección Ejemplo", "RFC123456", "Destinatario Ejemplo",
              "2024-10-23", "Muestra 1", "100% ALGODON", False)

        """
        c = canvas.Canvas(file_path, pagesize=letter)
        c.drawString(100, 750, "Informe de Resultados")
        c.drawString(100, 730, f"Fecha: {now.strftime('%Y-%m-%d %H:%M:%S')}")
        c.drawImage("captured_image.jpg", 100, 500, width=400, height=300)
        c.showPage()
        c.save()"""
        
        self.result_text.insert(tk.END, f"PDF guardado en: {file_path}\n")
    
    def histograma (img):
        for i, line in enumerate(img):
            for j, pixel in enumerate(line):
                value =  img[i][j]
                #print (value)
                if value < 65:
                    img[i][j] = 0
        return img


    def predict_image(self, image_path):
        #imagen = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        img_width, img_height = 150, 150

        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
       
        img = self.histograma(img)

        img = tf.keras.preprocessing.image.load_img(image_path, target_size=(img_width, img_height), color_mode='grayscale')   
        img_array = tf.keras.preprocessing.image.img_to_array(img)
        img_array = tf.expand_dims(img_array, 0)  # Crear una "batch" de tamaño 1

        predictions = loaded_model.predict(img_array)
        class_names = ['Acrilico', 'Algodon', 'Fibra sintetica', 'Otro']
        predicted_class = class_names[tf.argmax(predictions[0])]
        print(f"Predicted class: {predicted_class}")

    def on_closing(self):
        self.cap.release()
        self.root.destroy()




if __name__ == "__main__":
    root = tk.Tk()
    app = CameraApp(root)
    root.mainloop()
