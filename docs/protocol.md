# Protocolo

AX.25 a 1200 bit/s, AFSK Bell 202. La codificación incluye FCS, inserción de bits y NRZI. Las tramas UI transportan información sin establecer conexión; el modo conectado permite ensayar el intercambio con EasyTerm.

El ticket binario contiene 16 bytes: usuario (2), lugar (1), sensor (1), dato (2), observaciones (4), fecha (3) y hora (3). La telemetría APRS ASCII de los ensayos de beacon es un formato distinto del ticket binario.

Consultar lib/ax25.py, lib/ax25_rx.py, lib/ax25_connected.py y lib/ticket.py.
