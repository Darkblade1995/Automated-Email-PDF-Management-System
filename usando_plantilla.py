import smtplib
import json
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from jinja2 import Template


with open('config.json', 'r') as file:
    config = json.load(file)


config['from_email'] = config['username']

def enviar_correo_html(destinatario, asunto, template_path, datos):
    with open(template_path, 'r', encoding='utf-8') as file:
        plantilla = file.read()


    with smtplib.SMTP(config['smtp_server'], config['smtp_port']) as server:
        server.starttls()
        server.login(config['username'], config['password'])

        mensaje= MIMEMultipart('alternative')
        mensaje['From'] = config['from_email']
        mensaje['To'] = destinatario
        mensaje['Subject'] = asunto

        template = Template(plantilla)
        html = template.render(datos)

        parte_html = MIMEText(html, 'html')
        mensaje.attach(parte_html)

        server.send_message(mensaje)

#Ejemplo de uso:

if __name__ == "__main__":


    plantilla_html = """
    <html>
      <body>
        <h1>Hola {{ nombre }}!</h1>
        <p>Tu ID de usuario es: {{ id_usuario }}</p>
      </body>
    </html>
    """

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
