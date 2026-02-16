import smtplib
import json
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from jinja2 import Template


with open('config.json', 'r') as file:
    config = json.load(file)


config['from_email'] = config['username']

def enviar_correo_html(destinatario, asunto, plantilla, datos):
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
        'id_usuario': '12345'
    }


    try:
        enviar_correo_html(
            destinatario='hesoyamjesmond@hotmail.com',
            asunto='Prueba de correo HTML',
            plantilla=plantilla_html,
            datos=datos_usuario
        )
        print("Correo enviado exitosamente!")
    except Exception as e:
        print(f"Error al enviar el correo: {e}")    
