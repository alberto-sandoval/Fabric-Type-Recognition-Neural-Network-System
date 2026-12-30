# Librerías para interfaz y uso general
import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import os
import datetime
import informe  # Importar el módulo informe
import tensorflow as tf
import numpy as np
from ultralytics import YOLO

class CameraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Analizador de Fibra")
        
        # Cargar el modelo una sola vez
        #modelos con imagenes de 224 x 224
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_canny.h5" 
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_histograma.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_2_sobel.h5"  
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_3_canny.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_3_canny_3.h5" 
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_3_his.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_3_orig.h5" 
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_3_sob.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_4_org.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_4_his.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_cruzado_sobe.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\version 2\modelo_binario_mejorado_5_ori.h5"
        #Modelo VGG16 
        #Red VGG16 
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_1_img_canny.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_1_img_his.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_1_img_ori.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_1_img_sobel.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_2_img_his.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_2_img_org.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_2_img_sob.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes con imagenes 224 x 224\Red VGG16\version 2\Modelo_3_img_ori.h5"
        #Redes ResNet
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes ResNet\modelo_1_img_ori.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes ResNet\modelo_2_img_ori.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes ResNet\modelo_2_img_sob.h5"
        #Redes EfficientNet
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes EfficientNet\modelo_1_img_ori.h5"
        self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes EfficientNet\modelo_2_img_ori.h5"
        #self.model_path = r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes EfficientNet\modelo_1_img_sob.h5"

        self.loaded_model = tf.keras.models.load_model(self.model_path)
        self.class_names = ['Algodon', 'Fibra sintetica']  # Clases definidas en tu modelo
        #self.class_names = ['Fibra sintetica', 'Algodon']  # Clases definidas en tu modelo
        # Cargar el modelo entrenado YOLO
        #ruta_yolo=r"G:\Mi unidad\Materias\Trabajo Terminal 2\Redes YOLO\fiber_classification3[red1]\weights\best.pt"
        #ruta_yolo=r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\runs\classify\fiber_classification4\weights\best.pt" #red yolo img orig
        ruta_yolo=r"G:\Mi unidad\Materias\Trabajo Terminal 2\Interfaz\runs\classify\fiber_classification5\weights\best.pt" #red yolo con sobel 
        self.model = YOLO(ruta_yolo)  # Mejor modelo generado
        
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
        self.result_text = tk.Text(self.root, height=8, width=32)
        self.result_text.grid(row=1, column=1, columnspan=3, padx=10, pady=10, sticky="n")
        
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
        self.image_path = "captured_image.jpg"

        # Redimensionar la imagen capturada a 224x224 píxeles y convertir a escala de grises
        resized_image = cv2.resize(self.captured_image, (224, 224), interpolation=cv2.INTER_AREA)
        gray_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2GRAY)
        #imagen_filtrada = resized_image.copy()
        imagen_filtrada = cv2.cvtColor(resized_image, cv2.COLOR_BGR2GRAY)
        #Filtro de canny               
        imagen_canny = cv2.Canny(imagen_filtrada, 100, 200)

        if imagen_filtrada is not None:  # Comprobar que la imagen se haya cargado correctamente
             # Aplicar el filtro de alta frecuencia
            for i, line in enumerate(imagen_filtrada):
                 for j, pixel in enumerate(line):
                    value =  imagen_filtrada[i][j]
                    #print (value)
                    if value < 60:
                        imagen_filtrada[i][j] = 0

        # Convertir la imagen a escala de grises (requisito previo para Sobel)
        gray_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2GRAY)

        # Aplicar el filtro de Sobel en las direcciones X e Y
        sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)  # Sobel en X
        sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)  # Sobel en Y

        # Calcular la magnitud combinada de Sobel
        sobel_magnitude = cv2.magnitude(sobel_x, sobel_y)

        # Normalizar la magnitud a valores entre 0 y 255 para visualización
        sobel_normalized = cv2.normalize(sobel_magnitude, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)

        # Guardar la imagen procesada con el filtro de Sobel
        cv2.imwrite(self.image_path, sobel_normalized)
        #cv2.imwrite(self.image_path, imagen_filtrada)
        #cv2.imwrite(self.image_path, imagen_canny)
        #cv2.imwrite(self.image_path, gray_image)

        # Mostrar mensaje en la interfaz
        self.result_text.insert(tk.END, "Imagen capturada.\n")

    def process_image(self):
        if not hasattr(self, 'image_path') or not os.path.exists(self.image_path):
            self.result_text.insert(tk.END, "\nNo se ha capturado ninguna imagen para procesar.\n")
            return

        # Preprocesar imagen para el modelo
        #img = cv2.imread(self.image_path, cv2.IMREAD_GRAYSCALE) #imagen en escalas grises
        img = cv2.imread(self.image_path) #imagen a colores 
        
        img_array = tf.keras.preprocessing.image.img_to_array(img)
        img_array = tf.expand_dims(img_array, 0)  # Añadir batch y canal

        # Realizar predicción
        predictions = self.loaded_model.predict(img_array)
        max_prob = np.max(predictions[0])
        max_index = np.argmax(predictions[0])
        umbral = 0.6

        if max_prob < umbral:
            self.predicted_class = "Indefinido"
        else:
            self.predicted_class = self.class_names[max_index]
        results = self.model.predict(self.image_path)  # Realizar la predicción

        results = self.model.predict(self.image_path)  # Realizar la predicción

        # Obtener las probabilidades y los nombres de las clases
        probs = results[0].probs.data.cpu().numpy()  # Convertir el tensor a un arreglo NumPy
        class_names = results[0].names  # Nombres de las clases

        # Convertir las probabilidades a una lista
        probs_list = probs.tolist()

        # Encontrar la probabilidad más alta y su índice
        max_probability = max(probs_list)  # Probabilidad más alta
        max_index = probs_list.index(max_probability)  # Índice de la probabilidad más alta

        # Evaluar si la probabilidad más alta supera el 60%
        if max_probability < umbral:
            print("Clase predicha: Indefinido (ninguna probabilidad supera el 60%)")
        else:
            predicted_class = class_names[max_index]  # Nombre de la clase con mayor probabilidad
            if predicted_class == "fiber_type2":
                print("Fibra 100% Algodon")
                #self.result_text.insert("Red YOLO resultado: 100% Algodon")
                print(f"Clase predicha: {predicted_class} con probabilidad {max_probability:.2f}")
            elif predicted_class == "fiber_type1":
                print("Fibra 100% Fibra sintetica")
                #self.result_text.insert("Red YOLO resultado: 100% Fibra sintetica")
                print(f"Clase predicha: {predicted_class} con probabilidad {max_probability:.2f}")

        self.result_text.insert(tk.END, f"\nResultado: {self.predicted_class} \n(Confianza: {max_prob:.2f})\n")

    def finish_process(self):
        if not hasattr(self, 'predicted_class'):
            self.result_text.insert(tk.END, "\nNo se ha realizado ninguna predicción para generar el informe.\n")
            return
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
        num = contar_archivos_docx(str(folder_path[0:-1]))
        
        if num == 0:
            file_path = os.path.join(folder_path, f"Informe de resultados_001_{digitos}.docx")
        elif 10> num >=1:
            file_path = os.path.join(folder_path, f"Informe de resultados_00{str(num + 1)}_{digitos}.docx")
        elif 99>= num >=10:
            file_path = os.path.join(folder_path, f"Informe de resultados_0{str(num + 1)}_{digitos}.docx")
        else:
            file_path = os.path.join(folder_path, f"Informe de resultados_000_{digitos}.docx")

        #Prediccion de tela
        resultado = self.predicted_class
        #print (resultado)
        resultado = "100 % " + str(resultado)
        print (resultado) 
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
            self.result_text.insert(tk.END, f"\nError al generar el informe: {str(e)}\n")

        # Eliminar imagen capturada
        if hasattr(self, 'image_path') and os.path.exists(self.image_path):
            os.remove(self.image_path)

    def on_closing(self):
        self.cap.release()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CameraApp(root)
    root.mainloop()

#Error al generar el informe: '>' not supported between instances of 'int' and 'str'
