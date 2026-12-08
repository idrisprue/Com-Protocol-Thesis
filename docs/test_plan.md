# Pruebas de diciembre

Dejé esta rama aparte para no tocar la versión anterior. La idea es ver si podemos recibir mensajes más largos sin errores y comprobar que los mensajes enviados por radio lleguen a la computadora.

## Qué cambié y por qué

En las pruebas anteriores algunos mensajes llegaban bien, pero al aumentar su longitud empezaban a fallar.

La Pico tiene que leer los datos que entrega el MX614 a intervalos muy precisos. Si se atrasa un poco en cada lectura, ese error puede acumularse a medida que avanza el mensaje. Es una posible explicación de lo que vimos, pero todavía no sabemos si es la causa.

Por eso ajusté los tiempos de lectura, preparé la memoria antes de recibir y agregué una segunda forma de intentar recuperar el mensaje cuando la primera falla. También agregué avisos en consola para distinguir los problemas de lectura de los mensajes que llegan con errores.

Para la radio preparé una prueba que manda diez mensajes de 16 caracteres, porque nuestros tickets contienen 16 bytes de información.

## 1. Probar la recepción

Descargar la rama refactor/project-structure y copiar a la Pico la carpeta lib completa y los archivos experiments/reception/receive_connected.py y experiments/radio/transmit_ui.py. Copiar los scripts a la raíz de la Pico, junto a lib/. Ejecutar un programa por vez, sin otro main.py corriendo.

Usar el mismo circuito de las pruebas anteriores, ejecutar experiments/reception/receive_connected.py y conectar EasyTerm a NQNGND-0.

Escribir cada uno de estos mensajes directamente en EasyTerm y presionar Enter para enviarlo a la Pico. Repetir diez veces cada uno si hay tiempo:

- 16 caracteres: 0123456789ABCDEF
- 23 caracteres: 12345678901234567890123
- 32 caracteres: 0123456789ABCDEF0123456789ABCDEF
- 64 caracteres: repetir el mensaje de 32 dos veces.

Esperar la respuesta antes de enviar el siguiente. Anotar cuántos mensajes llegaron correctamente de cada longitud y guardar la consola completa. Si EasyTerm reenvía algún mensaje o agrega un salto de línea, anotarlo.

Si la consola avisa que hubo un atraso, significa que la Pico no pudo leer los datos a tiempo. Si avisa que el mensaje no es válido, significa que no pudo reconstruirlo correctamente. No hace falta contar cada aviso como un mensaje perdido, porque el programa puede intentar leer el mismo mensaje varias veces.

La Pico sigue guardando datos durante 700 ms cada vez que detecta una señal. Si un mensaje queda cortado por ese tiempo, tendremos que revisarlo.

## 2. Probar la transmisión por radio

Usar el mismo montaje que utilizaron en las pruebas anteriores con la radio. El programa experiments/radio/transmit_ui.py configura automáticamente la frecuencia asignada de 433,300 MHz y utiliza NQNGND-0, el identificador de las pruebas anteriores. Confirmar que ese indicativo esté autorizado para transmitir por radio.

Las conexiones previstas son las mismas del código anterior de Héctor: GPIO0 de la Pico a RXD de la radio, GPIO1 a TXD, GPIO2 a PTT y GND común. Si el montaje coincide, no hace falta cambiar nada. El programa activa y desactiva la transmisión automáticamente.

El programa manda diez mensajes numerados, desde TEST000000000000 hasta TEST000000000009.

En la computadora, usar Dire Wolf configurado a 1200 bps y comprobar si aparecen esos mensajes completos. Escuchar la radio no alcanza para saber si los datos llegaron bien.

Guardar la consola de la Pico y, si pueden, una grabación WAV del audio recibido, aunque Dire Wolf no consiga leerlo. Si aparece un error al configurar la radio, guardar el mensaje y no continuar hasta revisarlo.

Comprobar con el analizador que la señal de nuestra radio esté en 433,300 MHz. Si no coincide, revisar primero si la radio aceptó los comandos de configuración y si el pico medido corresponde a nuestra transmisión, antes de modificar el hardware. Usar la carga y atenuación adecuadas para la prueba. No conectar directamente la salida de potencia de la radio al analizador ni a una entrada de audio.

## 3. Sobre el circuito

Por ahora mantengamos el circuito tal como quedó después de las pruebas anteriores.

Solo necesito saber qué conexiones modificaron cuando usaron el amplificador y el ecualizador del MX614, y en qué punto colocaron la resistencia de 120 ohms. Una foto marcada o un dibujo de las conexiones me sirve para actualizar el esquemático.

CLK ya está conectado a VDD, así que no hace falta modificarlo ni volver a comprobarlo como parte de estas pruebas.

## Qué queremos comprobar

Primero, que podamos recibir los mensajes de 16 bytes que necesitamos para los tickets. Después, ver si también llegan correctamente los mensajes más largos. Por último, comprobar que los mensajes enviados por radio se puedan leer en la computadora.

Los cambios de software todavía son experimentales y falta validarlos con la Pico. No estamos dando por solucionado el problema hasta ver los resultados.
