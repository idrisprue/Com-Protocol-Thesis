# Cómo funciona el sistema

## Cuando enviamos un mensaje

La Pico arma el mensaje y le agrega la información que necesita AX.25 para que del otro lado sepan quién lo mandó y puedan comprobar si llegó bien. Después convierte el mensaje en una secuencia de niveles digitales que entrega al MX614. El módem convierte esos niveles en tonos y la radio los transmite.

## Cuando recibimos un mensaje

La radio entrega el audio al MX614. El módem recupera los niveles digitales y la Pico los lee para reconstruir el mensaje. Si la comprobación de errores (FCS) falla, no damos el mensaje por válido.

Con EasyTerm también podemos probar el ida y vuelta: la Pico recibe un pedido de conexión y responde. Es una prueba de laboratorio, no una implementación completa de todas las funciones de AX.25.

Todavía falta comprobar la recepción de mensajes largos y el envío por radio.
