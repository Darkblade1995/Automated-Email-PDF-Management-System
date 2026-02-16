import imaplib
import email
import json
from email.header import decode_header


#Cargar la configuracion
with open('config.json', 'r') as file:
    config = json.load(file)



def decodificar_header(header):
    """
    Decodifica headers con codificacion MIME
    """
    if header is None:
        return None
    decoded_fragments = decode_header(header)

    decoded_string = ""
    for fragment, charset in decoded_fragments:
        if isinstance(fragment, bytes):
            if charset is not None:
                decoded_string += fragment.decode(charset, errors='ignore')
            else:
                decoded_string += fragment.decode('utf-8', errors='ignore')
        else:
            decoded_string += fragment
    return decoded_string


def clasificar_email(remitente, asunto):
    """
       Clasifica un email basado en reglas simples
    """

    #Convertir a minusculas para mejorar comparacion
    if remitente:
        remitente = remitente.lower()
    if asunto:
        asunto = asunto.lower()



    #Reglas de clasficacion
    if asunto and ('urgente' in asunto or 'importante' in asunto):
        return 'ALTA PRIORIDAD'
    elif asunto and ('factura' in asunto or 'invoice' in asunto):
        return 'FACTURA'
    elif asunto and ('reunion' in asunto or 'meeting' in asunto):
        return 'CALENDARIO'
    elif remitente and 'noreply' in remitente:
        return 'AUTOMATICO'
    elif asunto and ('orden' in asunto or 'order' in asunto or 'reunion' in asunto):
        return 'ORDEN'

    return 'NORMAL' 


def procesar_email(email_message):
    """
     Procesa y clasifica cada email
    """
    #Obtener informacion basica y decodifcar
    remitente = decodificar_header(email_message.get('From'))
    asunto = decodificar_header(email_message.get('Subject'))
    fecha = email_message.get('Date') 

    #Clasficar email
    categoria = clasificar_email(remitente, asunto)

    print(f"Castegoria: {categoria}")
    print(f"De: {remitente}")
    print(f"Asunto: {asunto}")
    print("_" * 50)


def procesar_bandeja(limite=5):
    try:

        #Conectar a Gmail
        mail = imaplib.IMAP4_SSL('imap.gmail.com')
        mail.login(config['username'], config['password'])

        #Seleccionar bandeja de entrada
        mail.select('inbox')

        #Buscar todos los correos
        status, data = mail.search(None, 'ALL')

        if not data[0]:
            print("No hay correos en la bandeja")
            return
        
        #Obtener lista de IDS de correos
        mail_ids = data[0].split()

        #Obtener los ultimo 5 (O el limite especificado)
        ultimos_ids = mail_ids[-limite:] if len(mail_ids) >= limite else mail_ids

        print(f"Procesando los ultimos {len(ultimos_ids)} correos:")
        print("=" * 50)

        #Conteo de categorias
        categorias_count = {}

        #Procesar cada correo (del mas reciente al mas antiguo)
        for num in reversed(ultimos_ids):
            typ, data = mail.fetch(num, '(RFC822)' )
            raw_email = data[0][1]
            email_message = email.message_from_bytes(raw_email)


            #Procesar cada email
            procesar_email(email_message)

            #Contar categorias
            remitente = decodificar_header(email_message.get('From'))
            asunto = decodificar_header(email_message.get('Subject'))
            categoria = clasificar_email(remitente, asunto)
            categorias_count[categoria] = categorias_count.get(categoria, 0) + 1


        #Mostrar resumen de categorias
        print("\n RESUMEN DE CATEGORIAS: ")
        print("=" * 30)
        for categoria, count in categorias_count.items():
            print(f"{categoria}: {count}")


        #Cerrar conexion
        mail.close()
        mail.logout()

    except Exception as e:
        print(f"Error: {e}")


#Ejecutar
#
if __name__ == "__main__":
    #Procesar los ultimo 5 correos
    procesar_bandeja(limite=5)
    
                

        

