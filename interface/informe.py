from docx import Document
from docx.shared import Cm
from docx.oxml.ns import qn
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
        return 0
    # Contar archivos .docx
    cantidad = sum(1 for archivo in os.listdir(carpeta) if archivo.endswith('.docx'))
    return cantidad

def crear_informe(file_path, txt_file_path):
    """
    Crea un informe utilizando los datos del archivo TXT.
    :param file_path: Ruta donde se generará el informe.
    :param txt_file_path: Ruta del archivo TXT con los datos del cliente.
    """
    # Leer datos del cliente desde el archivo TXT
    datos = leer_datos_cliente(txt_file_path)
    if not datos:
        print("No se pudieron leer los datos del cliente.")
        return

    # Datos adicionales para el informe
    dirigido = "Destinatario Ejemplo"
    fecha_recepcion = datetime.now().strftime("%d/%m/%Y")
    identificacion_muestra = "Muestra 1"
    resultado = "100% ALGODÓN"
    metodo_acreditado = True

    # Crear un documento nuevo
    doc = Document()

    # Agregar una imagen al encabezado para que se muestre como fondo
    header = doc.sections[0].header
    header_paragraph = header.paragraphs[0]
    run = header_paragraph.add_run()
    image_path = "upiita-logo.png"
    run.add_picture(image_path, width=Cm(2.5))

    # Configurar el estilo de la imagen en XML para ajustarlo como fondo
    last_pic = header._element.xpath("//w:drawing")[-1]
    inline = last_pic.xpath(".//wp:inline")[0]
    inline.set(qn("wp:behindDoc"), "1")
    inline.set(qn("wp:anchor"), "page")

    # Creación del título
    titulo = doc.add_paragraph('INFORME DE RESULTADOS')
    paragraph_format = titulo.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Código de identificación
    digitos = datetime.now().strftime('%y')
    carpeta = os.path.dirname(file_path)
    num = contar_archivos_docx(carpeta)
    codigo = doc.add_paragraph(f"Código de Identificación:{num + 1:03}/{digitos}")
    paragraph_format = codigo.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    # Análisis
    analisis = doc.add_paragraph("Análisis cualitativo de identificación de fibra textil")
    paragraph_format = analisis.paragraph_format
    paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Fecha de ejecución
    fecha_ejecucion = datetime.now().strftime("%d/%m/%Y")

    # Tabla de datos del cliente
    table = doc.add_table(rows=7, cols=2)
    table.style = 'Light Grid Accent 1'
    table.rows[0].cells[0].text = 'Nombre del Cliente:'
    table.rows[0].cells[1].text = datos.get("Cliente", "N/A")
    table.rows[1].cells[0].text = 'Dirección del Cliente:'
    table.rows[1].cells[1].text = datos.get("Dirección", "N/A")
    table.rows[2].cells[0].text = 'RFC:'
    table.rows[2].cells[1].text = datos.get("RFC", "N/A")
    table.rows[3].cells[0].text = 'Dirigido a:'
    table.rows[3].cells[1].text = dirigido
    table.rows[4].cells[0].text = 'Fecha de recepción:'
    table.rows[4].cells[1].text = fecha_recepcion
    table.rows[5].cells[0].text = 'Fecha de ejecución:'
    table.rows[5].cells[1].text = fecha_ejecucion
    table.rows[6].cells[0].text = 'Fecha de emisión:'
    table.rows[6].cells[1].text = fecha_ejecucion

    # Detalles adicionales
    x = doc.add_paragraph("\nCondiciones ambientales de proceso (% humedad y temperatura °C):")
    x.add_run("\nMétodo utilizado:").bold = True
    x.add_run(" AATCC 20A-VIGENTE Análisis Cuantitativo de contenido de fibra.")
    x.add_run(f"\nIdentificación de la muestra procesada: {identificacion_muestra}")
    x.add_run("\nResultado:").bold = True
    x.add_run(resultado)

    # Condiciones de método
    metodo_condicion = "Método acreditado" if metodo_acreditado else "Método no acreditado"
    p = doc.add_paragraph(f"Condición de método: [X] {metodo_condicion}, [ ] {('Método no acreditado' if metodo_acreditado else 'Método acreditado')}")
    p.add_run("\n\n“Los resultados emitidos en este informe solamente corresponden al item sometido a este método de redes neuronales en aplicación con la norma [AATCC 20A-VIGENTE Análisis Cuantitativo de contenido de fibra]”").italic = True

    # Firmas
    doc.add_paragraph("\n\nAutorizó   \t\t\t\t\t\t\t\t\t  Revisó", style='BodyText').alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph("Gerente de Producción   \t\t\t\t\t\t   Signatario autorizado", style='BodyText').alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Guardar documento
    doc.save(file_path)
    print(f"Documento generado con éxito en {file_path}.")

# Ejemplo de uso
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
txt_file_path = os.path.join(desktop_path, "Datos Cliente.txt")
output_file_path = os.path.join(desktop_path, "Informe Generado.docx")
crear_informe(output_file_path, txt_file_path)


"""
crear_informe(
                cliente="Cliente Ejemplo",
                direccion="Dirección Ejemplo",
                rfc="RFC123456",
                dirigido="Destinatario Ejemplo",
                fecha_recepcion="2024-10-23",
                identificacion_muestra="Muestra 1",
                resultado="100% ALGODÓN",
                metodo_acreditado=True,
                file_path=r"C:\Users\susal\Desktop\January\03\Informe de resultados_2025_01_03_22_59.docx"
            )
"""

"""
crear_informe(
                cliente="Cliente Ejemplo",
                direccion="Dirección Ejemplo",
                rfc="RFC123456",
                dirigido="Destinatario Ejemplo",
                fecha_recepcion="2024-10-23",
                identificacion_muestra="Muestra 1",
                resultado="100% ALGODÓN",
                metodo_acreditado=True,
                #file_path=r"C:\Users\susal\Desktop\January\05\Informe de resultados_2025_01_03_22_59.docx"
                file_path=r"C:\Users\susal\Desktop\January\05\Informe de resultados_001_25.docx"
            )
#"""

#Error al generar el informe: cannot access local variable 'codigo' where it is not associated with a value
#Error al generar el informe: [Errno 2] No such file or directory: 'C:/Users/susal/Desktop/January/05/Informe de resultados_001/25.docx'
#Error al generar el informe: type object 'datetime.datetime' has no attribute 'datetime'
