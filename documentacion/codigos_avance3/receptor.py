
from microbit import *
import radio
import music

# Configuracion de radio
radio.on()
radio.config(group=20, power=7)

# Variables
sistema_activado = True
alerta_en_curso = False

inicio_alerta = 0
etapa_alerta = 0

# Iniciar alerta
def iniciar_alerta():

    global alerta_en_curso
    global inicio_alerta
    global etapa_alerta

    alerta_en_curso = True
    inicio_alerta = running_time()
    etapa_alerta = 0

    display.show(Image.ANGRY)

# Detener alerta
def detener_alerta():

    global alerta_en_curso
    global etapa_alerta

    alerta_en_curso = False
    etapa_alerta = 0

    music.stop()

# Controlar sonidos y pantalla
def actualizar_alerta():

    global alerta_en_curso
    global etapa_alerta

    if not alerta_en_curso:
        return

    tiempo = running_time() - inicio_alerta

    if etapa_alerta == 0 and tiempo >= 2000:

        display.scroll("ALERT", delay=90, wait=False)
        etapa_alerta = 1

    elif etapa_alerta == 1 and tiempo >= 6000:

        music.pitch(220, 200, pin=None, wait=False)
        etapa_alerta = 2

    elif etapa_alerta == 2 and tiempo >= 7200:

        music.pitch(440, 200, pin=None, wait=False)
        etapa_alerta = 3

    elif etapa_alerta == 3 and tiempo >= 8400:

        music.pitch(880, 200, pin=None, wait=False)
        etapa_alerta = 4

    elif etapa_alerta == 4 and tiempo >= 9600:

        alerta_en_curso = False
        display.show(Image.HAPPY)

# Procesar mensajes recibidos
def on_received_string(mensaje):

    global sistema_activado

    if mensaje == "off":

        sistema_activado = False

        detener_alerta()
        display.show(Image.NO)

        print("SISTEMA DESACTIVADO")

    elif mensaje == "on":

        sistema_activado = True

        detener_alerta()
        display.show(Image.HAPPY)

        print("SISTEMA ACTIVADO")

    elif mensaje == "alert" and sistema_activado:

        if not alerta_en_curso:

            print("ALERTA RECIBIDA")
            iniciar_alerta()

# Programa principal
display.show(Image.HAPPY)

print("Esperando alertas...")

while True:

    mensaje = radio.receive()

    if mensaje is not None:

        print("Mensaje recibido:", mensaje)

        on_received_string(mensaje)

    if sistema_activado and alerta_en_curso:

        actualizar_alerta()

    sleep(20)
