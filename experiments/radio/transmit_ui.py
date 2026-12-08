"""Prueba TX AX.25 UI con radio DRA818U. No transmite hasta configurar frecuencia."""
from machine import Pin, UART
from time import sleep_ms, ticks_us, ticks_add, ticks_diff
import gc
from lib.mx614 import MX614
from lib.settings import MODEM_PINS, RADIO_FREQUENCY, STATION_CALLSIGN, STATION_SSID, RADIO_PTT, RADIO_TX, RADIO_RX
from lib.ax25_connected import frame_to_nrzi_levels
from lib.ax25 import make_ui_frame
from lib.dra818u import DRA818U

FREQ = RADIO_FREQUENCY
CALL = STATION_CALLSIGN
SSID = STATION_SSID
def frame(payload):
    return make_ui_frame("APRS", 0, CALL, SSID, payload, command_bit=True)


def send(payload, modem, radio):
    levels = frame_to_nrzi_levels(frame(payload), preamble_flags=60, postamble_flags=5)
    gc.collect()
    modem.set_txd(1)
    modem.set_tx_1200()
    sleep_ms(20)
    try:
        radio.set_transmit(True)
        sleep_ms(300)
        gc.disable()
        try:
            deadline = ticks_us()
            for i, level in enumerate(levels):
                modem.set_txd(level)
                deadline = ticks_add(deadline, 834 if i % 3 == 2 else 833)
                while ticks_diff(deadline,ticks_us()) > 0:
                    pass
                if ticks_diff(ticks_us(),deadline) >= 833:
                    raise RuntimeError("Atraso TX")
        finally:
            gc.enable()
        sleep_ms(100)
    finally:
        radio.set_transmit(False)
        modem.set_rx_1200()

def main():
    if not FREQ:
        raise ValueError("Completar FREQ antes de transmitir")
    modem = MX614(*MODEM_PINS)
    ptt = Pin(RADIO_PTT, Pin.OUT, value=1)
    uart = UART(0, baudrate=9600, tx=Pin(RADIO_TX), rx=Pin(RADIO_RX), timeout=1000)
    radio = DRA818U(uart, ptt, sleep_ms)
    radio.configure(FREQ)
    for i in range(10):
        payload = ("TEST%012d" % i).encode()
        print("TX", payload)
        send(payload, modem, radio)
        sleep_ms(5000)

if __name__ == "__main__":
    main()
