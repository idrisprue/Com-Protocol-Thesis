# Arquitectura

En transmisión, la aplicación construye el payload, lo encapsula en AX.25, aplica bit stuffing y NRZI, y entrega los niveles digitales al MX614. El módem genera la señal AFSK que se aplica a la radio.

En recepción, el MX614 demodula la señal y la Pico muestrea RXD, reconstruye los bits, valida el FCS e interpreta la trama. El modo conectado responde a las tramas de control de EasyTerm.

La lógica de protocolo reside en lib/. Los programas de experiments/ permiten verificar por separado las distintas etapas. La sincronización y la integración por radio permanecen en validación.
