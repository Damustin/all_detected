
from microbit import *
import machine
import utime
import radio
import music

# Configuracion de radio
radio.on()
radio.config(group=20, power=7)

# Variables
alarma_activada = False
sistema_activado = True
alerta_en_curso = False

DISTANCIA_ALERTA = 50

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

# Detener inmediatamente la alerta
def detener_alerta():

    global alerta_en_curso
    global etapa_alerta

    alerta_en_curso = False
    etapa_alerta = 0

    music.stop()

# Controlar la alerta sin bloquear
def actualizar_alerta():

    global alerta_en_curso
    global etapa_alerta

    if not alerta_en_curso:
        return

    tiempo = running_time() - inicio_alerta

    # Mostrar ALERT despues de 2 segundos
    if etapa_alerta == 0 and tiempo >= 2000:

        display.scroll("ALERT", delay=90, wait=False)
        etapa_alerta = 1

    # Primer sonido
    elif etapa_alerta == 1 and tiempo >= 6000:

        music.pitch(220, 200, pin=None, wait=False)
        etapa_alerta = 2

    # Segundo sonido
    elif etapa_alerta == 2 and tiempo >= 7200:

        music.pitch(440, 200, pin=None, wait=False)
        etapa_alerta = 3

    # Tercer sonido
    elif etapa_alerta == 3 and tiempo >= 8400:

        music.pitch(880, 200, pin=None, wait=False)
        etapa_alerta = 4

    # Finalizar alerta
    elif etapa_alerta == 4 and tiempo >= 9600:

        alerta_en_curso = False
        display.show(Image.HAPPY)

# Enviar alerta por radio
def send_alert():

    radio.send("alert")
    print("ALERTA ENVIADA POR RADIO")

# Medir distancia con HC-SR04
def medir_distancia():

    pin0.write_digital(0)
    utime.sleep_us(2)

    pin0.write_digital(1)
    utime.sleep_us(10)
    pin0.write_digital(0)

    tiempo = machine.time_pulse_us(pin1, 1, 30000)

    if tiempo > 0:

        distancia = tiempo / 58
        return distancia

    return None

# Programa principal
display.show(Image.HAPPY)

while True:

    # Boton A: desactivar sistema
    if button_a.was_pressed():

        sistema_activado = False
        alarma_activada = False

        detener_alerta()

        radio.send("off")
        display.show(Image.NO)

        print("SISTEMA DESACTIVADO")

    # Boton B: activar sistema
    elif button_b.was_pressed():

        sistema_activado = True
        alarma_activada = False

        detener_alerta()

        radio.send("on")
        display.show(Image.HAPPY)

        print("SISTEMA ACTIVADO")

    # Ejecutar solamente si esta activado
    if sistema_activado:

        if alerta_en_curso:

            actualizar_alerta()

        else:

            distancia = medir_distancia()

            if distancia is not None:

                print("Distancia:", round(distancia), "cm")

                if distancia <= DISTANCIA_ALERTA and not alarma_activada:

                    alarma_activada = True

                    send_alert()
                    iniciar_alerta()

                elif distancia > 55:

                    alarma_activada = False

    sleep(20)
