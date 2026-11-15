
# Documentación Técnica

*Período: Segundo semestre de 2026*

Este documento contiene la documentación técnica del proyecto **ALL DETECTED**, desarrollado para el curso **Laboratorio STEAM+** de la tecnicatura **Redes y Software** del **Instituto Tecnológico de Informática (ITI)** de **UTU**, año 2026.

# Proyecto: ALL DETECTED

## 1. Integrantes

- Rafael Nunes
- Damián Márquez
- Simón Burgués
- Lucas Belén

## 2. Descripción

**ALL DETECTED** es un proyecto de seguridad que busca detectar posibles movimientos o presencias no autorizadas en una vivienda y comunicar una alerta a otro espacio.

El sistema utiliza dos placas micro:bit V2 y un sensor ultrasónico HC-SR04 para representar una situación en la que una vivienda es vigilada y otra recibe una advertencia mediante señales visuales y sonoras.

El objetivo de ALL DETECTED es contribuir a la seguridad de las viviendas, permitiendo detectar posibles movimientos relacionados con un intento de robo y enviar una alerta a otra vivienda, para que sus ocupantes puedan tomar conocimiento de la situación y actuar a tiempo.

---

## 3. Componentes utilizados

Para la construcción de ALL DETECTED se utilizaron los siguientes componentes electrónicos y materiales:

| Componente | Cantidad | Función |
|---|---|---|
| micro:bit V2 | 2 | Procesar información, comunicarse por radio y generar alertas. |
| Sensor ultrasónico HC-SR04 | 1 | Medir la distancia a objetos cercanos. |
| Placa de expansión | 1 | Facilitar la conexión del sensor con la micro:bit. |
| Cables de conexión | Varios | Conectar los componentes electrónicos. |
| Maquetas | 2 | Representar las viviendas del sistema. |


*Componentes electrónicos utilizados en ALL DETECTED.*

![Componentes electrónicos de ALL DETECTED](imagenes/Componentes_ALL_DETECTED.png)


*Maquetas que representan la Vivienda 1 y la Vivienda 2.*

![Maquetas de ALL DETECTED](imagenes/Maquetas_ALL_DETECTED.png)


---

## 4. Diseño mecánico

Para representar el funcionamiento del sistema se construyeron dos maquetas que simulan viviendas independientes. Ambas cuentan con paredes, puertas y ventanas, permitiendo identificar los espacios utilizados durante la demostración.

La **Vivienda 1** representa el lugar que se desea vigilar. En su interior se ubicaron una micro:bit, una placa de expansión y el sensor ultrasónico HC-SR04, encargados de detectar la presencia de objetos cercanos.

La **Vivienda 2** representa el lugar desde donde se recibe la advertencia. En ella se colocó la segunda micro:bit, que recibe las alertas enviadas por radio.

Esta distribución permite representar una situación en la que se detecta un posible ingreso no autorizado y se comunica una advertencia a otra vivienda.


*Vista superior del montaje completo de ALL DETECTED, mostrando ambas viviendas y la distribución de los componentes electrónicos.*

![Montaje completo de ALL DETECTED](imagenes/Montaje_Completo_ALL_DETECTED.png)


---

## 5. Diseño electrónico

El diseño electrónico de ALL DETECTED se basa en la conexión del sensor ultrasónico HC-SR04 a una micro:bit V2 mediante una placa de expansión, además de la comunicación inalámbrica entre ambas placas.

### Conexión del sensor HC-SR04

El sensor utiliza cuatro terminales: VCC para la alimentación, GND para la conexión a tierra, TRIG para emitir el pulso de medición y ECHO para recibir la señal de retorno.

Las conexiones realizadas se representan en el siguiente diagrama:


*Diagrama de conexiones del sensor HC-SR04 con la micro:bit y la placa de expansión.*

![Diagrama de conexiones del HC-SR04](imagenes/Conexiones_HC-SR04.png)



### Comunicación entre las micro:bit

La micro:bit emisora procesa las mediciones del sensor y transmite los mensajes correspondientes mediante radio.

La segunda micro:bit funciona como receptora y responde a los mensajes recibidos, permitiendo generar alertas sin necesidad de una conexión física entre ambas viviendas.

Para establecer la comunicación configuramos ambas placas en el **grupo de radio 20**, utilizando una potencia de transmisión de 7.

---

## 6. Desarrollo del software

Para el funcionamiento de ALL DETECTED desarrollamos dos programas en **MicroPython**, uno para la micro:bit emisora y otro para la receptora.

### Programación de la emisora

La micro:bit emisora, ubicada en la Vivienda 1, se encarga de medir la distancia mediante el sensor ultrasónico HC-SR04.

Cuando detecta un objeto a **50 cm o menos**, activa una advertencia en su pantalla LED, reproduce una secuencia de tres tonos y envía el mensaje `alert` a la micro:bit receptora.

Para evitar activaciones repetidas, el programa espera a que el objeto se aleje a más de **55 cm** antes de permitir una nueva alerta.

**Código completo:** [Micro:bit emisora](codigos_avance3/emisor.py)

### Programación de la receptora

La segunda micro:bit, ubicada en la Vivienda 2, permanece a la espera de los mensajes enviados por radio.

Cuando recibe el mensaje `alert`, activa una advertencia visual mediante su pantalla LED y reproduce una secuencia sonora utilizando el parlante integrado.

De esta manera, ambas viviendas reciben una advertencia cuando se detecta un objeto dentro de la distancia establecida.

**Código completo:** [Micro:bit receptora](codigos_avance3/receptor.py)

### Activación y desactivación del sistema

Incorporamos una función que permite controlar el sistema mediante los botones de la micro:bit emisora.

- **Botón A:** desactiva el sistema, interrumpe la alarma y envía el mensaje `off` a la receptora.
- **Botón B:** vuelve a activar el sistema y envía el mensaje `on` a la receptora.

Cuando desactivamos el sistema, ambas micro:bit muestran una X en sus pantallas LED. Al volver a activarlo, muestran una cara feliz.

Además, el programa evita que las alertas se repitan continuamente mientras un objeto permanece dentro de la distancia establecida. Para generar una nueva alerta, el objeto debe alejarse a más de 55 cm y volver a acercarse a 50 cm o menos.

### Pruebas de funcionamiento

Para comprobar el funcionamiento de ALL DETECTED, realizamos una demostración utilizando las dos viviendas, las micro:bit y el sensor ultrasónico HC-SR04.

Durante la prueba se muestra cómo el sistema detecta un objeto a una distancia de 50 cm o menos, transmite una alerta por radio y activa las señales visuales y sonoras en ambas micro:bit.

También se demuestra el funcionamiento de los botones A y B, que permiten desactivar y volver a activar el sistema, incluyendo la interrupción de una alerta en curso.

**Video 1.** [Demostración del funcionamiento completo de ALL DETECTED](videos/Funcionamiento_ALL_DETECTED.mp4).

---

## 7. Referencias y recursos

**Repositorio de GitHub:** https://github.com/Damustin/all_detected

**Documentación de los avances:**

- [Avance 1](https://github.com/Damustin/all_detected/blob/branch-auxiliary/documentacion/avance1.md)
- [Avance 2](https://github.com/Damustin/all_detected/blob/branch-auxiliary/documentacion/avance2.md)
- [Avance 3](https://github.com/Damustin/all_detected/blob/branch-auxiliary/documentacion/avance3.md)

**Herramienta de programación:** MicroPython para micro:bit.
