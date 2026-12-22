# Librerias para interfaz y uso general
import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import os
import datetime
import informe  # Importar el módulo informe
import tensorflow as tf
import numpy as np
import shutil
from scipy.signal import find_peaks
import matplotlib.pyplot as plt

class CameraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador de Fibra")
        
        self.cap = cv2.VideoCapture(1)
        
        # Configuración de la cuadrícula
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=2)
        self.root.grid_columnconfigure(1, weight=1)

        # Botones de captura, procesar y finalizar
        self.capture_button = ttk.Button(self.root, text="Captura", command=self.capture_image)
        self.capture_button.grid(row=0, column=1, padx=10, pady=10, sticky="nw")
        
        self.process_button = ttk.Button(self.root, text="Procesar", command=self.process_image)
        self.process_button.grid(row=0, column=2, padx=10, pady=10, sticky="nw")

        self.finish_button = ttk.Button(self.root, text="Finalizar", command=self.finish_process)
        self.finish_button.grid(row=0, column=3, padx=10, pady=10, sticky="nw")
        
        # Visualizador de cámara web
        self.camera_frame = ttk.Label(self.root)
        self.camera_frame.grid(row=1, column=0, rowspan=2, padx=10, pady=10, sticky="nsew")
        
        # Área de texto para resultados
        self.result_text = tk.Text(self.root, height=5, width=30)
        self.result_text.grid(row=1, column=1, columnspan=3, padx=10, pady=10, sticky="n")
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        self.update_camera_frame()

    def detectar_umbral_por_histograma(imagen, self):
        """
        Detecta el valor mínimo después del pico de luz en el histograma de la imagen.

        Args:
            imagen (numpy.ndarray): Imagen en escala de grises.

        Returns:
            int: Valor del umbral detectado.
        """
        # Calcular el histograma de la imagen
        histograma = cv2.calcHist([imagen], [0], None, [256], [0, 256]).flatten()
        # Detectar los mínimos locales en el histograma
        inverted_histogram = -histograma
        valleys, _ = find_peaks(inverted_histogram)
        # Detectar el índice del pico principal (máximo del histograma)
        pico_maximo = np.argmax(histograma)
        # Buscar el primer valle después del pico máximo
        valle_despues_pico = next((v for v in valleys if v > pico_maximo), None)
        if valle_despues_pico is None:
            raise ValueError("No se encontró un mínimo después del pico principal.")
        
        return valle_despues_pico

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
        self.image_path = "captured_image.jpg"
        # Redimensionar la imagen a 150x150 píxeles
        #resized_image = cv2.resize(self.captured_image, (150, 150), interpolation=cv2.INTER_AREA)
        # Redimensionar la imagen a 224x224 píxeles
        resized_image = cv2.resize(self.captured_image, (224, 224), interpolation=cv2.INTER_AREA)
        # Guardar la imagen redimensionada
        cv2.imwrite(self.image_path, resized_image)
        #cv2.imwrite(self.image_path, imagen_filtrada)
        # Mostrar mensaje en la interfaz
        self.result_text.insert(tk.END, "Imagen capturada.\n")

    def process_image(self):
        if not hasattr(self, 'image_path') or not os.path.exists(self.image_path):
            self.result_text.insert(tk.END, "\nNo se ha capturado ninguna imagen para procesar.\n")
            return

        def predict_image(image_path):
            # Modelo de ejemplo (reemplaza con tu modelo)
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Modelo_1_v2_img_ori.h5"
            path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2.h5"
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2.h5"  # Cambia por la ruta de tu modelo
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_sobel.h5"  # Cambia por la ruta de tu modelo
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_histograma.h5"  # Cambia por la ruta de tu modelo

            #Modelo VGG16 
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_1_img_his.h5"
            
            loaded_model = tf.keras.models.load_model(path)

            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) #imagne en escalas grises 
            #img = cv2.imread(image_path) #imagen a colores 
            img_array = tf.keras.preprocessing.image.img_to_array(img)
            img_array = tf.expand_dims(img_array, 0)  # Crear una "batch" de tamaño 1

            predictions = loaded_model.predict(img_array)
            class_names = ['Algodon', 'Fibra sintetica']
            predicted_class = class_names[tf.argmax(predictions[0])]
            return predicted_class

        # Obtener resultado de la predicción
        resultado = predict_image(self.image_path)
        self.result_text.insert(tk.END, f"\nResultado: {resultado}\n")

    def finish_process(self):
        def predict_image(image_path):
            #modelos con imagenes de 150 x 150
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 150 x 150\Modelo_V2_1_img_ori.h5" #Modelo con imagenes originales 
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 150 x 150\Modelo_2_img_his.h5" #Modelo con imagenes histograma
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 150 x 150\Modelo_3_img_sobel.h5" #Modelo con imagenes histograma y sobel
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 150 x 150\Modelo_4_img_canny.h5" #Modelo con imagenes histograma y canny
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 150 x 150\Modelo_5_img_canny.h5" #Modelo con imagenes histograma y canny sigma3
            
            #modelos con imagenes de 224 x 224
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Modelo_1_v2_img_ori.h5"
            path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2.h5"
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2.h5"  # Cambia por la ruta de tu modelo
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_sobel.h5"  # Cambia por la ruta de tu modelo
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_histograma.h5"  # Cambia por la ruta de tu modelo

            #Modelo VGG16 
            #path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_1_img_his.h5"

            loaded_model = tf.keras.models.load_model(path)

            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) #imagne en escalas grises 
            #img = cv2.imread(image_path) #imagen a colores 
        
            img_array = tf.keras.preprocessing.image.img_to_array(img)
            img_array = tf.expand_dims(img_array, 0)  # Crear una "batch" de tamaño 1

            predictions = loaded_model.predict(img_array)
            #print(predictions)
            #class_names = ['Acrilico', 'Algodon', 'Fibra sintetica']
            class_names = ['Algodon', 'Fibra sintetica']
            #class_names = ['Poliester', 'Algodon', 'Acrilico', 'Indefinido']
            predicted_class = class_names[tf.argmax(predictions[0])]
            #print(f"Predicted class: {predicted_class}")
            return str(predicted_class)


        #Funcion para contar cantidad de archivos guardados (informes)
        def contar_archivos_docx(carpeta):
            if not os.path.exists(carpeta):
                return "La carpeta especificada no existe."
            
            # Contar archivos .docx
            cantidad = sum(1 for archivo in os.listdir(carpeta) if archivo.endswith('.docx'))
            return (cantidad)

        #Generador de ruta de archivo
        now = datetime.datetime.now()
        folder_path = f"C:/Users/susal/Desktop/{now.strftime('%B')}/{now.strftime('%d')}/"
        os.makedirs(folder_path, exist_ok=True)
        digitos = datetime.datetime.now()
        digitos = digitos.strftime('%Y')
        digitos = digitos[-2:] #ultimos dos digitos del año para codigo de identificacion 
        #num = self.contar_archivos_docx(file_path[0:-44])
        #print(folder_path[0:-1])
        #print(type(folder_path))
        num = contar_archivos_docx(str(folder_path[0:-1]))
        #print(f"numero de archivos:{num}")
        #file_path = os.path.join(folder_path, f"Informe de resultados_{now.strftime('%d_%m_%Y_%H_%M')}.docx")
        #file_path = os.path.join(folder_path, f"Informe de resultados_006_{digitos}.docx")
        if num == 0:
            file_path = os.path.join(folder_path, f"Informe de resultados_001_{digitos}.docx")
        elif 10> num >=1:
            file_path = os.path.join(folder_path, f"Informe de resultados_00{str(num + 1)}_{digitos}.docx")
        elif 99>= num >=10:
            file_path = os.path.join(folder_path, f"Informe de resultados_0{str(num + 1)}_{digitos}.docx")
        else:
            file_path = os.path.join(folder_path, f"Informe de resultados_000_{digitos}.docx")

        #Prediccion de tela
        resultado = predict_image("G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\captured_image.jpg")
        #print (resultado)
        resultado = "100 % " + resultado
        print (resultado) 
        
        # Generar informe
        try:
            informe.crear_informe(
                cliente="Cliente Ejemplo",
                direccion="Dirección Ejemplo",
                rfc="RFC123456",
                dirigido="Destinatario Ejemplo",
                fecha_recepcion=now.strftime("%Y-%m-%d"),
                identificacion_muestra="Muestra 1",
                resultado=resultado,
                metodo_acreditado=True,
                file_path=file_path
            )
            self.result_text.insert(tk.END, f"\nInforme generado en: {file_path}\n")
        except Exception as e:
            self.result_text.insert(tk.END, f"Error al generar el informe: {str(e)}\n")


        if hasattr(self, 'image_path') and os.path.exists(self.image_path):
            os.remove(self.image_path)  # Eliminar la imagen capturada
        self.result_text.insert(tk.END, "\nImagen eliminada.\n")
        

    def on_closing(self):
        self.cap.release()
        #self.finish_process()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CameraApp(root)
    root.mainloop()
