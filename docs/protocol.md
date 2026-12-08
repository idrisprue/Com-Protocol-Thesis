# Cómo se arma un mensaje

Usamos AX.25 a 1200 bits por segundo. Una trama es el mensaje completo que se transmite: incluye las direcciones, los datos y una comprobación de errores llamada FCS.

Antes de transmitir, agregamos banderas para marcar los límites del mensaje, insertamos bits cuando corresponde (bit stuffing) y convertimos los bits a niveles digitales mediante NRZI. El MX614 transforma esos niveles en tonos de 1200 y 2200 Hz (Bell 202).

## Nuestro ticket

El ticket ocupa 16 bytes:

| Campo | Bytes |
|---|---:|
| Usuario | 2 |
| Lugar | 1 |
| Sensor | 1 |
| Dato | 2 |
| Observaciones | 4 |
| Fecha | 3 |
| Hora | 3 |

Los mensajes de texto de 16 caracteres que usamos para probar la radio tienen el mismo tamaño que el ticket, pero no son tickets reales. Los mensajes APRS del beacon también tienen otro formato.

## Dos maneras de probar

- UI: mandamos un mensaje sin establecer una conexión previa.
- EasyTerm conectado: primero se establece la conexión y después se intercambian datos y respuestas.

El código está en lib/ax25.py, lib/ax25_rx.py, lib/ax25_connected.py y lib/ticket.py.
