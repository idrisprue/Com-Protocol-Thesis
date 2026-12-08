# Pruebas de diciembre

Dejé esta rama aparte para no modificar el código que ya veníamos probando. La idea es solucionar lo de los mensajes largos que se desincronizaban y ver si podemos recibir bien los mensajes enviados por radio.

## Qué cambié

- Ajusté los tiempos con los que la Pico lee los bits y preparé la memoria antes de empezar a recibir, para intentar no perder información.
- Agregué una segunda forma de decodificar que intenta corregir el desfase si la primera no funciona.
- Agregué mensajes en consola para saber mejor qué pasó cuando no llega una trama válida.
- Adapté el código de la radio para mandar diez mensajes cortos de 16 bytes, que es el tamaño de los tickets que necesitamos transmitir.

## Cómo probarlo

Descargar esta rama (fix/ax25-synchronization), copiar la carpeta lib completa y los archivos connected_ax25.py y radio_tx_test.py a la Pico. Ejecutar uno por vez, sin otro main.py corriendo.

### 1. Recepción

Con el mismo montaje que usamos antes, ejecutar connected_ax25.py y conectar EasyTerm a NQNGND-0.

Mandar estos mensajes de a uno, diez veces cada uno si hay tiempo:

- 16 caracteres: 0123456789ABCDEF
- 23 caracteres: 12345678901234567890123
- 32 caracteres: 0123456789ABCDEF0123456789ABCDEF
- 64 caracteres: repetir el de 32 dos veces.

Esperar la respuesta antes de mandar el siguiente. Guardar la consola completa y anotar cuántos mensajes llegaron bien. Si EasyTerm agrega un salto de línea o hace reintentos, anotarlo también.

### 2. Transmisión con la radio

Usar el mismo montaje de la prueba anterior. Ejecutar radio_tx_test.py después de completar FREQ e indicativo autorizado. El código usa GPIO0 y GPIO1 para UART y GPIO2 para PTT (activo en bajo); confirmar que coincidan con el montaje.

El programa manda diez mensajes, desde TEST000000000000 hasta TEST000000000009. La idea es ver si Dire Wolf (AFSK 1200) los recibe completos.

Guardar la consola de la Pico y, si pueden, una grabación WAV del audio recibido, aunque no decodifique. Si falla algún comando AT, guardar la respuesta sin saltar el error. Confirmar la frecuencia real y usar carga y atenuación adecuadas para el ensayo; no conectar RF de potencia directamente al analizador ni a audio.

## Cosas que me faltan confirmar

- Qué pines del MX614 puentearon y cómo quedó conectado el ecualizador.
- Qué nivel tiene CLK (el código supone funcionamiento sin retiming).
- Dónde quedó la resistencia de 120 ohms respecto del capacitor de entrada.

Por ahora no cambiaría nada del circuito. Si tienen tiempo de medir audio, anotar también si los valores son RMS o pico a pico.

## Notas

La captura sigue siendo de 700 ms. Si aparece un aviso de atraso, significa que la Pico no pudo mantener el tiempo de lectura; no es lo mismo que un error de FCS. Los rechazos que muestra la consola pueden contar varias veces una misma trama. El ajuste de fase es experimental y todavía falta probar el código en la Pico. No puse un límite de 16 bytes al receptor: ese es el tamaño mínimo que necesitamos validar para los tickets.
