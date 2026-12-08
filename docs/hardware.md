# Hardware

Raspberry Pi Pico (RP2040), MX614 y radio DRA818U para los ensayos actuales.

| GPIO Pico | Señal |
|---|---|
| 8 | TXD |
| 9 | RXD |
| 10 | RDY |
| 11 | DET |
| 12 | M0 |
| 13 | M1 |
| 0 | UART TX hacia RXD de radio |
| 1 | UART RX desde TXD de radio |
| 2 | PTT activo en bajo |

MX614: M0=1, M1=0 para TX; M0=0, M1=0 para RX a 1200 bit/s. CLK conectado a VDD según confirmación del montaje. Frecuencia asignada: 433,300 MHz. Confirmar indicativo autorizado antes de radiar.

Las modificaciones analógicas del montaje todavía deben trasladarse al esquemático. No se presupone su topología exacta.
