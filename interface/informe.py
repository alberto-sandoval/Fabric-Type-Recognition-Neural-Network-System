from docx import Document
#import aspose.words as aw
from docx.shared import Inches
from docx.shared import Cm
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import parse_xml
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
import os


def leer_datos_cliente(file_path):
    """
    Lee un archivo TXT y convierte los datos en un diccionario.
    :param file_path: Ruta del archivo TXT.
    :return: Diccionario con los datos del cliente.
    """
    datos_cliente = {}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                if "=" in line:
                    clave, valor = line.strip().split("=", 1)
                    datos_cliente[clave.strip()] = valor.strip().strip('"')
        return datos_cliente
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        return None

def contar_archivos_docx(carpeta):
    if not os.path.exists(carpeta):
        return "La carpeta especificada no existe."
    
    # Contar archivos .docx
    cantidad = sum(1 for archivo in os.listdir(carpeta) if archivo.endswith('.docx'))
    return (cantidad)

# Ejemplo de uso
#carpeta = r"C:\Users\susal\Desktop\December\06"  # Reemplaza con la ruta de tu carpeta
#resultado = contar_archivos_docx(carpeta)
#print(f"Cantidad de archivos .docx: {resultado}")

def crear_informe(cliente, direccion, rfc, dirigido, fecha_recepcion, identificacion_muestra, resultado, metodo_acreditado,file_path):
    # Leer datos del cliente desde el archivo TXT
    txt_file_path =r"C:\Users\susal\Desktop\Datos Cliente.txt"
    datos = leer_datos_cliente(txt_file_path)
    if not datos:
        print("No se pudieron leer los datos del cliente.")
        return

    # Datos adicionales para el informe
    dirigido = "Destinatario Ejemplo"
    fecha_recepcion = datetime.now().strftime("%d/%m/%Y")
    identificacion_muestra = "Muestra 1"
    #resultado = "100% ALGODÓN"
    metodo_acreditado = True
    
    
    # Crear un documento nuevo
    doc = Document()
    # Agregar una imagen al encabezado para que se muestre como fondo
    header = doc.sections[0].header
    header_paragraph = header.paragraphs[0]

    # Establecer el fondo usando XML personalizado en el encabezado (docx no admite directamente imágenes de fondo)
    run = header_paragraph.add_run()
    image_path = "upiita-logo.png"
    #run.add_picture(image_path, width=Inches(6))
    run.add_picture(image_path, width=Cm(2.5))

    # Configurar el estilo de la imagen en XML para ajustarlo como fondo
    last_pic = header._element.xpath("//w:drawing")[-1]
    inline = last_pic.xpath(".//wp:inline")[0]
    inline.set(qn("wp:behindDoc"), "1")  # Colocar la imagen detrás del texto
    inline.set(qn("wp:anchor"), "page")  # Anclar la imagen para que sea visible en toda la página

    #Creacion del titulo
    TITULO = doc.add_paragraph('INFORME DE RESULTADOS')
    paragraph_format = TITULO.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado


    # Datos del informe, codigo de identificacion 
    now = datetime.now()
    folder_path = f"C:/Users/susal/Desktop/{now.strftime('%B')}/{now.strftime('%d')}/"
    os.makedirs(folder_path, exist_ok=True)
    digitos = datetime.now()
    digitos = digitos.strftime('%Y')
    digitos = digitos[-2:] #ultimos dos digitos del año para codigo de identificacion 
    #print (file_path)
    #num = contar_archivos_docx(file_path[0:-44])#file path con fecha
    num = contar_archivos_docx(file_path[0:-34])#file path con codigo
    if num == 0:
        codigo = doc.add_paragraph(f"Código de Identificación:001/{digitos}")
    elif 10> num >=1:
         codigo = doc.add_paragraph(f"Código de Identificación:00{str(num + 1)}/{digitos}")
    elif 99> num >=10:
         codigo = doc.add_paragraph(f"Código de Identificación:0{str(num + 1)}/{digitos}")
    else:
        codigo = doc.add_paragraph(f"Código de Identificación:001/{digitos}")
    paragraph_format = codigo.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT #alineacion a la derecha

    #Analisis
    analisis = doc.add_paragraph("Análisis cualitativo de identificación de fibra textil")
    paragraph_format = analisis.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado

    #Fecha de ejecucion 
    fecha_ejecucion = datetime.now()
    fecha_ejecucion = fecha_ejecucion.strftime("%d/%m/%Y") #fecha de ejecucion del infrome 

    #Tabla de datos del cliente
    table = doc.add_table(rows=7, cols=2) #creacion de la tabla de los datos 
    table.style = 'Light Grid Accent 1' #tabla combinada de azul y blnaco
    table.rows[0].cells[0].text = 'Nombre del Cliente:'
    table.rows[0].cells[1].text = datos.get("Cliente", "N/A")
    table.rows[1].cells[0].text = 'Dirección del Cliente:'
    table.rows[1].cells[1].text = datos.get("Dirección", "N/A")
    table.rows[2].cells[0].text = 'RFC:'
    table.rows[2].cells[1].text = datos.get("RFC", "N/A")
    table.rows[3].cells[0].text = 'Dirigido a:'
    table.rows[3].cells[1].text = datos.get("Dirigido a", "N/A") #dirigido
    table.rows[4].cells[0].text = 'Fecha de recepción:'
    table.rows[4].cells[1].text = fecha_recepcion
    table.rows[5].cells[0].text = 'Fecha de ejecución:'
    table.rows[5].cells[1].text = fecha_ejecucion
    table.rows[6].cells[0].text = 'Fecha de emisión:'
    table.rows[6].cells[1].text = fecha_ejecucion
    
    #Detalles adicionales 
    x = doc.add_paragraph("\nCondiciones ambientales de proceso (65% +/- 4% humedad y temperatura 20°C +/- 2°C):")
    x.add_run("\nMétodo utilizado:").bold = True
    x.add_run(" AATCC 20A-VIGENTE Análisis Cuantitativo de contenido de fibra.")
    x.add_run(f"\nIdentificación de la muestra procesada: {identificacion_muestra}")
    x.add_run("\nResultado:").bold = True
    x.add_run(resultado)

    # Condiciones de método
    metodo_condicion = "Método acreditado" if metodo_acreditado else "Método no acreditado"
    p = doc.add_paragraph(f"Condición de método: [X] {metodo_condicion}, [ ] {('Método no acreditado' if metodo_acreditado else 'Método acreditado')}")
    p.add_run ("\n\n“Los resultados emitidos en este informe solamente corresponden al item sometido a este método de redes neuronales en aplicación con la norma [AATCC 20A-VIGENTE Análisis Cuantitativo de contenido de fibra]”").italic = True

    # Firmas
    f1 = doc.add_paragraph("\n\nAutorizó  					       Revisó")
    paragraph_format = f1.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado
    f2 = doc.add_paragraph("Gerente de Producción                      	                    Signatario autorizado")
    paragraph_format = f2.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado
    f3 = doc.add_paragraph("\n____________________________	               	  ___________________________")
    paragraph_format = f3.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado
    f4 = doc.add_paragraph("Nombre y firma 		 		      Nombre y firma\n")
    paragraph_format = f4.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado

    # Información final
    pagina = doc.add_paragraph("\n\n\n\nPágina 1 de 1")
    paragraph_format = pagina.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    
    #Pie de pagina Nombre de la escuela Direccion etc. 
    #doc.add_paragraph("\nUnidad Profesional Interdisciplinaria en Ingeniería y Tecnologías Avanzadas \nDirección: Avenida Instituto Politécnico Nacional No. 2580, Col. Barrio la Laguna Ticomán, Gustavo A. Madero, Ciudad de México, C.P. 07340. Teléfono: 57296000, extensión 56806")
    sections = doc.sections
    section = sections[0]
    footer = section.footer 
    pie = footer.add_paragraph("Unidad Profesional Interdisciplinaria en Ingeniería y Tecnologías Avanzadas \nDirección: Avenida Instituto Politécnico Nacional No. 2580, Col. Barrio la Laguna Ticomán, Gustavo A. Madero, Ciudad de México, C.P. 07340. Teléfono: 57296000, extensión 56806")
    paragraph_format = pie.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER #alineacion centrado

    #Generacion de nombre de archivo 
    #fecha_actual = datetime.now()
    #fecha_actual = fecha_actual.strftime("%m_%d_%Y_%H_%M")
    #fecha_actual = fecha_actual + ".docx"

    # Guardar documento
    doc.save(file_path)
    print("Documento generado con éxito.")

# Parámetros de ejemplo
#crear_informe("Cliente Ejemplo", "Dirección Ejemplo", "RFC123456", "Destinatario Ejemplo",
#             "2024-10-23", "Muestra 1", "100% ALGODON", False)


