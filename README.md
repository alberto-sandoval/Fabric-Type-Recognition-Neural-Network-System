# 🧵 Fabric Type Recognition — Neural Network System

> Sistema de reconocimiento automático de tipos de tela mediante redes neuronales profundas, con interfaz gráfica de usuario y prototipo físico integrado.

---

## 📋 Tabla de Contenidos

- [Descripción General](#-descripción-general)
- [Estructura del Repositorio](#-estructura-del-repositorio)
- [Versiones del Proyecto](#-versiones-del-proyecto)
- [Modelos de Redes Neuronales](#-modelos-de-redes-neuronales)
- [Interfaz Gráfica](#-interfaz-gráfica)
- [Base de Datos](#-base-de-datos)
- [Prototipo Físico](#-prototipo-físico)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Resultados y Métricas](#-resultados-y-métricas)
- [Contribuidores](#-contribuidores)

---

## 📌 Descripción General

Este proyecto implementa un sistema de visión artificial para la **clasificación automática de tipos de tela** (algodón, poliéster, seda, lino, etc.) a partir de imágenes. Se desarrollaron y compararon tres arquitecturas de redes neuronales:

- **YOLO** — Detección en tiempo real
- **CNN personalizada** — Red convolucional desde cero
- **VGG16** — Transferencia de aprendizaje con arquitectura profunda

El sistema incluye una interfaz gráfica en Python, una base de datos de imágenes propia y un prototipo físico diseñado en SolidWorks para captura automatizada de muestras.

---

## 📁 Estructura del Repositorio

```
fabric-recognition/
│
├── 📂 dataset/                    # Base de datos de imágenes
│   ├── raw/                       # Imágenes originales sin procesar
│   ├── processed/                 # Imágenes preprocesadas y normalizadas
│   ├── train/                     # Conjunto de entrenamiento
│   ├── val/                       # Conjunto de validación
│   └── test/                      # Conjunto de prueba
│       └── classes.txt            # Etiquetas de clases de tela
│
├── 📂 models/                     # Modelos entrenados
│   ├── yolo/                      # Pesos y configuración YOLO
│   ├── cnn/                       # Modelo CNN personalizado
│   └── vgg16/                     # Modelo con VGG16 fine-tuning
│
├── 📂 interface/                  # Interfaces gráficas (versiones)
│   ├── v1/                        # Primera versión de la interfaz
│   ├── v2/                        # Segunda versión (mejorada)
│   └── v3/                        # Versión actual (estable)
│
├── 📂 training/                   # Scripts de entrenamiento
│   ├── train_yolo.py
│   ├── train_cnn.py
│   └── train_vgg16.py
│
├── 📂 evaluation/                 # Scripts de evaluación y métricas
│   ├── evaluate.py
│   └── confusion_matrix.py
│
├── 📂 prototype/                  # Prototipo físico
│   └── solidworks/                # Archivos .SLDPRT y .SLDASM
│
├── 📂 notebooks/                  # Jupyter notebooks de experimentación
│
├── requirements.txt
└── README.md
```

---

## 🔀 Versiones del Proyecto

El desarrollo del proyecto evolucionó en versiones bien definidas. Se recomienda explorar las ramas del repositorio para acceder a cada una.

| Versión | Rama Git | Red Neuronal | Interfaz | Estado |
|---------|----------|-------------|----------|--------|
| v1.0 | `model/cnn-v1` | CNN básica | Interfaz v1 (CLI) | ✅ Completa |
| v2.0 | `model/vgg16-v1` | VGG16 transfer learning | Interfaz v2 (tkinter) | ✅ Completa |
| v3.0 | `model/yolo-v1` | YOLOv8 | Interfaz v3 (CustomTkinter) | ✅ Estable |
| v3.1 | `main` | YOLOv8 + mejoras | Interfaz v3 refinada | 🚧 Activo |

### Cómo cambiar de versión

```bash
# Listar todas las ramas disponibles
git branch -a

# Cambiar a una versión específica
git checkout model/vgg16-v1

# Volver a la versión principal
git checkout main
```

---

## 🧠 Modelos de Redes Neuronales

### 1. CNN Personalizada (`models/cnn/`)

Red convolucional diseñada desde cero para clasificación de texturas.

**Arquitectura:**
```
Input (224x224x3)
  → Conv2D(32) + ReLU + MaxPool
  → Conv2D(64) + ReLU + MaxPool
  → Conv2D(128) + ReLU + MaxPool
  → Flatten
  → Dense(256) + Dropout(0.5)
  → Dense(N_CLASSES) + Softmax
```

**Entrenamiento:**
```bash
python training/train_cnn.py --epochs 50 --batch_size 32 --lr 0.001
```

---

### 2. VGG16 — Transfer Learning (`models/vgg16/`)

Arquitectura VGG16 preentrenada en ImageNet con fine-tuning en el dataset de telas.

**Capas congeladas:** Primeras 15 capas convolucionales  
**Capas reentrenadas:** Fully connected personalizado

**Entrenamiento:**
```bash
python training/train_vgg16.py --epochs 30 --freeze_layers 15 --batch_size 16
```

---

### 3. YOLO — Detección en Tiempo Real (`models/yolo/`)

Basado en YOLOv8 para detección y clasificación en tiempo real desde cámara o video.

**Entrenamiento:**
```bash
python training/train_yolo.py --data dataset/data.yaml --epochs 100 --imgsz 640
```

**Inferencia en tiempo real:**
```bash
python training/train_yolo.py --source 0  # 0 = cámara web
```

---

## 🖥️ Interfaz Gráfica

El proyecto incluye tres versiones de interfaz, todas en Python.

### Versión 3 (Actual) — `interface/v3/`

```bash
python interface/v3/main.py
```

**Funciones principales:**
- Carga de imágenes desde archivo o cámara en vivo
- Selección del modelo a utilizar (CNN / VGG16 / YOLO)
- Visualización de predicción con porcentaje de confianza
- Historial de clasificaciones
- Exportación de resultados a CSV

### Versiones anteriores

| Versión | Tecnología | Descripción |
|---------|-----------|-------------|
| v1 | `argparse` + PIL | Solo consola, sin GUI |
| v2 | `tkinter` | Primera interfaz visual, un modelo a la vez |
| v3 | `CustomTkinter` | Multi-modelo, interfaz moderna |

---

## 🗄️ Base de Datos

### Descripción del Dataset

| Clase | # Imágenes Train | # Imágenes Val | # Imágenes Test |
|-------|-----------------|----------------|-----------------|
| Algodón | — | — | — |
| Poliéster | — | — | — |
| Seda | — | — | — |
| Lino | — | — | — |
| Mezclilla | — | — | — |
| **Total** | **—** | **—** | **—** |

> 💡 Completa la tabla con los números reales de tu dataset.

### Preprocesamiento

Las imágenes fueron procesadas con el siguiente pipeline:

```python
# pipeline de preprocesamiento aplicado
- Redimensionado: 224x224 píxeles
- Normalización: [0, 1]
- Aumento de datos (solo entrenamiento):
    · Rotación ±30°
    · Flip horizontal y vertical
    · Ajuste de brillo ±20%
    · Zoom aleatorio 10%
```

### Generación del dataset aumentado

```bash
python dataset/augment.py --input dataset/raw/ --output dataset/processed/ --factor 5
```

---

## 🔩 Prototipo Físico

El prototipo físico fue diseñado en **SolidWorks** para estandarizar la captura de imágenes de las muestras de tela bajo condiciones controladas de iluminación y distancia.

### Archivos disponibles en `prototype/solidworks/`

- `base_soporte.SLDPRT` — Base de soporte para la cámara
- `porta_muestra.SLDPRT` — Porta-muestra de tela
- `ensamble_completo.SLDASM` — Ensamble del sistema completo
- `renders/` — Imágenes renderizadas del prototipo

### Componentes del prototipo

- Soporte de cámara con altura ajustable
- Área de captura con iluminación LED difusa
- Porta-muestra removible y estandarizado
- Conexión USB para integración directa con la interfaz Python

---

## ⚙️ Requisitos

### Software

- Python 3.9+
- CUDA 11.8+ *(recomendado para entrenamiento con GPU)*

### Librerías Python

```bash
pip install -r requirements.txt
```

**Contenido de `requirements.txt`:**

```
torch>=2.0.0
torchvision>=0.15.0
ultralytics>=8.0.0        # YOLOv8
tensorflow>=2.12.0        # VGG16 / CNN
opencv-python>=4.8.0
customtkinter>=5.2.0
Pillow>=10.0.0
numpy>=1.24.0
pandas>=2.0.0
matplotlib>=3.7.0
scikit-learn>=1.3.0
```

---

## 🚀 Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/fabric-recognition.git
cd fabric-recognition

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate       # Linux / macOS
venv\Scripts\activate          # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Verificar instalación
python -c "import torch; print(torch.__version__)"
```

---

## 📖 Uso

### Clasificación rápida desde consola

```bash
# Con CNN
python inference.py --model cnn --image ruta/imagen.jpg

# Con VGG16
python inference.py --model vgg16 --image ruta/imagen.jpg

# Con YOLO (tiempo real desde cámara)
python inference.py --model yolo --source 0
```

### Interfaz gráfica

```bash
python interface/v3/main.py
```

### Entrenamiento completo desde cero

```bash
# Preparar dataset
python dataset/prepare.py

# Entrenar todos los modelos
python training/train_cnn.py
python training/train_vgg16.py
python training/train_yolo.py

# Evaluar y comparar
python evaluation/evaluate.py --all
```

---

## 📊 Resultados y Métricas

| Modelo | Accuracy | Precision | Recall | F1-Score | Tiempo inferencia |
|--------|----------|-----------|--------|----------|-------------------|
| CNN | — % | — % | — % | — % | — ms |
| VGG16 | — % | — % | — % | — % | — ms |
| YOLO | — % | — % | — % | — % | — ms (RT) |

> 💡 Completa esta tabla con los resultados de tus experimentos. Puedes generarlos con `python evaluation/evaluate.py --report`.

---

## 👥 Contribuidores

| Nombre | Rol |
|--------|-----|
| — | Desarrollo de modelos |
| — | Diseño de interfaz |
| — | Diseño del prototipo físico |

---

## 📄 Licencia

Este proyecto fue desarrollado con fines académicos. Todos los derechos reservados © 2024.

---

<div align="center">
  <sub>Proyecto de Redes Neuronales · Python · SolidWorks</sub>
</div>
"# Fabric-Type-Recognition-Neural-Network-System" 
