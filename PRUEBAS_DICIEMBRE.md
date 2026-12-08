# Pruebas de diciembre — sincronización AX.25

Héctor, dejé esta rama aparte para no tocar la versión que ya veníamos usando. La idea es ver si podemos mejorar la recepción de los mensajes largos y comprobar la transmisión por radio con mensajes cortos.

## Qué cambié

- En connected_ax25.py reservé el buffer antes de DET y corregí el período de muestreo: ahora alterna 104 y 105 us para llegar a 9600 muestras/s en promedio. Si se pierde un período, se corta la captura y se informa en consola.
- En lib/ax25_rx.py mantuve la búsqueda original de ocho fases y agregué una segunda opción que ajusta la fase con las transiciones de RXD. Es experimental. Se informa qué método funcionó y cuántos candidatos se rechazaron por formato o FCS (no son paquetes únicos).
- radio_tx_test.py reutiliza las funciones AX.25 del repo, transmite diez tramas UI con 16 bytes numerados, verifica respuestas AT y activa el módem antes del PTT. No es una baliza APRS de posición.

## Cómo probar

En la PC:
```sh
git clone -b fix/ax25-synchronization https://github.com/idrisprue/Com-Protocol-Thesis.git
cd Com-Protocol-Thesis
```
Si ya tienen el repo: git fetch origin y git switch fix/ax25-synchronization (guardar cambios locales antes).

Copiar lib/ completo y connected_ax25.py y radio_tx_test.py a la Pico. Ejecutar un programa por vez desde VS Code/MicroPico; no dejar otro main.py ejecutándose en paralelo.

### 1. Recepción (primero)

Usar el mismo montaje que funcionó con EasyTerm. Ejecutar connected_ax25.py, conectar a NQNGND-0 y mandar 10 mensajes separados de cada longitud: 16, 23, 32 y 64 caracteres ASCII. Por ejemplo 0123456789ABCDEF para 16. Contar posibles CR/LF y PID aparte. Esperar la respuesta antes de enviar el siguiente. Guardar consola completa, incluso si falla. Anotar cuántos llegaron bien y si hubo reintentos. Si aparece atraso RX, avisarme; no es lo mismo que un FCS inválido.

### 2. Transmisión por radio

Ejecutar radio_tx_test.py con el DRA818U conectado: UART0 GPIO0 TX / GPIO1 RX cruzados con la radio, PTT GPIO2 activo bajo, masa común y niveles compatibles. Mantener el acondicionamiento de audio que corresponda al esquema. Completar FREQ e indicativo autorizado antes de emitir; verificar frecuencia real y usar carga/atenuación adecuada en banco. No conectar salida RF de potencia directamente al analizador ni a una entrada de audio.

Dire Wolf en AFSK 1200, con audio del receptor. Deberían aparecer TEST000000000000 hasta TEST000000000009 como información AX.25 UI. Guardar consola AT y audio WAV aunque no decodifique. Si hay tiempo, grabar también TXOUT del MX614 con entrada de audio acondicionada para comparar. Si un comando AT falla, guardar respuesta y no saltar la validación sin revisar el manual de esa versión.

## Hardware

De las pruebas anteriores tengo anotado el puente del operacional, uso del ecualizador y resistencia de 120 ohm entre RX audio y GND. Falta confirmar los nodos exactos y el estado de CLK con esquema o continuidad. El software supone RXD directo sin retiming. No cambiar puentes ni resistencia a ciegas. Anotar amplitudes y si son RMS o pico a pico.

## Pendientes

La ventana RX sigue siendo de 700 ms; si una trama queda cortada habrá que ajustar la captura. La prueba de fase no sustituye una recuperación de reloj robusta. No está validado todavía en la Pico ni por RF. El objetivo mínimo es recibir los tickets de 16 bytes sin errores; no se impone un límite artificial al receptor. No confundir emisión RF con decodificación correcta.
