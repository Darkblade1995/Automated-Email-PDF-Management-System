import schedule
import time
import smtplib
from email.mime.text import MIMEText
import json

#Cargar config
with open('config.json', 'r') as file:
    config = json.load(file)


def enviar_informe():
    #Crear email
    msg = MIMEText("Informe semanal: Todo OK!")
    msg['Subject'] = "Informe Semanal"
    msg['From'] = config['username']
    msg['To'] = "hesoyamjesmond@gmail.com"

    #Enviar
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login(config['username'], config['password'])
        server.send_message(msg)


        print("Informe enviado!")  

#Programar
schedule.every(1).minutes.do(enviar_informe)

#Ejecutar
while True:
    schedule.run_pending()
    time.sleep(60)
          