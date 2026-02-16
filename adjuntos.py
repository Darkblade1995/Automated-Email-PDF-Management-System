import smtplib
import json
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText 
from email.mime.application import MIMEApplication
from jinja2 import Template
from reportlab.pdfgen import canvas
import io

#Cargar la configuracion desde el archivo JSON
with open('config.json', 'r') as file:
    config = json.load(file)


#Agregar la direccion 'from' al config si no esta
config['from_email'] = config['username']

def generar_pdf_reporte(datos):
    buffer =io.BytesIO()
    pdf = canvas.Canvas(buffer)



    #Titulo
    pdf.drawString(100, 800, f"Reporte de {datos['fecha']}")

    # Saludo
    pdf.drawString(100, 750, f"Hola {datos['nombre']}")

    #Items
    y = 700
    for item in datos['items']:
        pdf.drawString(100, y, f"{item['title']}: {item['value']}")
        y -= 30

    pdf.save()
    buffer.seek(0)
    return buffer    


def enviar_correo_html(destinatario, asunto, template_path, datos):
    #Leer plantilla desde archivo
    with open(template_path, 'r', encoding='utf-8') as file:
        plantilla = file.read()


    #Generar PDF
    pdf_buffer = generar_pdf_reporte(datos)

    with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
        server.starttls()
        server.login(config['username'], config['password'])

        mensaje = MIMEMultipart('alternative')
        mensaje['From'] = config['from_email']
        mensaje['To'] = destinatario
        mensaje['Subject'] = asunto

        template = Template(plantilla)
        html = template.render(datos)

        parte_html = MIMEText(html, 'html')
        mensaje.attach(parte_html)


        # Adjuntar PDF
        parte_pdf = MIMEApplication(pdf_buffer.read(), _subtype='pdf')
        parte_pdf.add_header('Content-Disposition', 'attachment', filename='reporte.pdf')
        mensaje.attach(parte_pdf)

        server.send_message(mensaje)

    

#Ejemplo de uso:

if __name__ == "__main__":


    datos_usuario = {
        'nombre': 'Juan',
        'fecha': '15 de Mayo de 2025',
        'items': [
            {'title': 'Ventas totales', 'value': '$1,000'},
            {'title': 'Clientes nuevos', 'value': '25'},
            {'title': 'Productos mas vendidos', 'value': 'Laptop Pro X1'}

        ]

 
    }


    try:
        enviar_correo_html(
            destinatario='hesoyamjesmond@hotmail.com',
            asunto='Prueba de correo HTML',
            template_path='plantilla.html',
            datos=datos_usuario
        )
        print("Correo enviado exitosamente!")
    except Exception as e:
        print(f"Error al enviar el correo: {e}")    