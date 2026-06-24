import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.callbacks import ModelCheckpoint
import matplotlib.pyplot as plt
import cv2
import numpy as np
from matplotlib import pyplot as plt


# Directorio del dataset
#dataset_dir = 'Dataset'
#dataset_dir = 'G:/Mi unidad/Materias/Trabajo Terminal 1/INTERFAZ/Dataset' #base de datos sin filtro 
dataset_dir = 'G:/Mi unidad/Materias/Trabajo Terminal 1/INTERFAZ/Base de datos' #base de datos con filtro 

# Parámetros
img_width, img_height = 150, 150
batch_size = 32
epochs = 180
input_shape = (img_width, img_height, 1)


# Generadores de datos
train_datagen = ImageDataGenerator(
    rescale=1./255,
    shear_range=0.2,  # Comentado para activación de data augmentation
    zoom_range=0.2,  # Comentado para activación de data augmentation
    horizontal_flip=True,  # Comentado para activación de data augmentation
    validation_split=0.3)  # 70% training, 30% validation

train_generator = train_datagen.flow_from_directory(
    dataset_dir,
    target_size=(img_width, img_height),
    color_mode='grayscale',  # Configurar para imágenes en escala de grises
    batch_size=batch_size,
    class_mode='categorical',# INVESTIFAR LOS DEMAS TIPOS 
    subset='training')

validation_generator = train_datagen.flow_from_directory(
    dataset_dir,
    target_size=(img_width, img_height),
    color_mode='grayscale',  # Configurar para imágenes en escala de grises
    batch_size=batch_size,
    class_mode='categorical',
    subset='validation')


# Construcción del modelo
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=input_shape), #RED CONVOLUCIONAL 
    MaxPooling2D(pool_size=(2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Flatten(),
    Dense(512, activation='relu'),
    Dropout(0.5),  # Comentado para activar dropout
    Dense(4, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])


# Entrenamiento del modelo
history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // batch_size,
    validation_steps=validation_generator.samples // batch_size,
    epochs=epochs,
    validation_data=validation_generator)


# Evaluación del modelo
plt.plot(history.history['accuracy'], label='Precision')
plt.plot(history.history['val_accuracy'], label='Validacion de precision')
plt.xlabel('Epocas')
plt.ylabel('Precision')
plt.legend(loc='lower right')
plt.show()

# Guardar el modelo entrenado
model.save('fabric_classifier_model_grayscale.h5') #`model.save('my_model.keras')` or `keras.saving.save_model(model, 'my_model.keras')`

# Cargar el mejor modelo guardado para usarlo más tarde
#G:\Mi unidad\Materias\Trabajo Terminal 1\INTERFAZ\Clasificador_Imagenes\fabric_classifier_model_grayscale.h5
loaded_model = tf.keras.models.load_model('G:/Mi unidad/Materias/Trabajo Terminal 1/INTERFAZ/Clasificador_Imagenes/fabric_classifier_model_grayscale.h5')

# Ejemplo de cómo usar el modelo cargado para predecir
def predict_image(image_path):
    #imagen = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    #kernel = np.array([[-1, -1, -1], [-1,  8, -1], [-1, -1, -1]])
    #imagen_filtrada = cv2.filter2D(imagen, -1, kernel)


    img = tf.keras.preprocessing.image.load_img(image_path, target_size=(img_width, img_height), color_mode='grayscale')
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = tf.expand_dims(img_array, 0)  # Crear una "batch" de tamaño 1

    predictions = loaded_model.predict(img_array)
    class_names = ['Nylon', 'Cotton', 'Polyester', 'Unclassified']
    #class_names = ['Poliester', 'Algodon', 'Acrilico', 'Indefinido']
    predicted_class = class_names[tf.argmax(predictions[0])]
    print(f"Predicted class: {predicted_class}")

# Ejemplo de uso
#predict_image('Dataset/Nylon/img_208.png')
predict_image("G:/Mi unidad/Materias/Trabajo Terminal 1/INTERFAZ/Dataset/Acrilico/20240613-143254-826.jpg")
#predict_image("G:/Mi unidad\Materias/Trabajo Terminal 1/INTERFAZ/Base de datos/Poliester/045.jpg")


