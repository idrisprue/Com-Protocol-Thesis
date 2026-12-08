# Protocolo de comunicaciones para Pehuensat III

Tesis de Ingeniería Electrónica — Universidad Nacional del Comahue.

La idea del proyecto es que la Pico pueda armar un mensaje, enviarlo por el módem y la radio, y que del otro lado se pueda recuperar la información sin errores. Usamos AX.25 a 1200 bit/s, el MX614 y, para las pruebas actuales, la radio DRA818U.

## Si querés hacer una prueba, empezá acá

| Qué querés probar | Qué archivo usar |
|---|---|
| Los tonos del módem | experiments/modem/tone_1200.py o tone_2200.py |
| Recibir mensajes desde EasyTerm | experiments/reception/receive_connected.py |
| Recibir un mensaje UI sin conexión | experiments/reception/receive_ui.py |
| Enviar diez mensajes por radio | experiments/radio/transmit_ui.py |
| Probar el beacon APRS | [Guía del beacon](experiments/beacon/README.md) |

1. Descargá esta rama desde Code → Download ZIP y descomprimila.
2. Abrí Thonny y conectá la Pico.
3. Copiá la carpeta lib completa a la Pico, sin sacar los archivos de adentro.
4. Copiá el programa que quieras probar a la raíz de la Pico y ejecutalo. Si hay un main.py que arranca solo, detenelo antes de hacer la prueba.

No hace falta cargar todos los programas ni ejecutarlos juntos.

Para las pruebas pendientes de recepción y radio, seguí [esta guía paso a paso](docs/test_plan.md).

## Dónde está cada cosa

- lib/: el código que comparten los programas. Si hay que cambiar los pines o la frecuencia, mirá lib/settings.py.
- experiments/: programas para probar cada parte por separado.
- tests/: pruebas que se pueden correr en la computadora, sin conectar la Pico.
- config/: configuración de Dire Wolf.
- docs/: explicaciones y guías.
- main.py: programa de integración experimental, todavía no es el firmware definitivo.

## Si querés comprobar el código sin hardware

Abrí una terminal en la carpeta del proyecto con Python 3 instalado y ejecutá:

```bash
python -m unittest discover -s tests -v
```

Si aparece OK, pasaron las pruebas de software. Eso no significa que la radio o el circuito ya estén funcionando bien. GitHub también ejecuta estas pruebas al subir cambios.

## Más información

[Cómo funciona el sistema](docs/architecture.md) · [Cómo se arma un mensaje](docs/protocol.md) · [Conexiones](docs/hardware.md) · [EasyTerm](docs/easyterm_guide.md)

## Qué falta comprobar

Todavía tenemos que verificar que lleguen bien los mensajes largos y que Dire Wolf pueda leer los mensajes enviados por radio. La frecuencia asignada es 433,300 MHz. Confirmar autorización del indicativo antes de transmitir y usar la carga y atenuación adecuadas; no conectar la salida de potencia directamente a una entrada de audio o al analizador.
