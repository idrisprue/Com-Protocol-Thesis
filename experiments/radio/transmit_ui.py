"""Prueba TX AX.25 UI con radio DRA818U. No transmite hasta configurar frecuencia."""
from machine import Pin, UART
from time import sleep_ms, ticks_us, ticks_add, ticks_diff
import gc
from lib.mx614 import MX614
from lib.settings import MODEM_PINS, RADIO_FREQUENCY, STATION_CALLSIGN, STATION_SSID, RADIO_PTT, RADIO_TX, RADIO_RX
from lib.ax25_connected import frame_to_nrzi_levels
from lib.ax25 import ax25_fcs

FREQ = RADIO_FREQUENCY
CALL = STATION_CALLSIGN
SSID = STATION_SSID
modem = MX614(*MODEM_PINS)
ptt = Pin(RADIO_PTT, Pin.OUT, value=1)
radio = UART(0, baudrate=9600, tx=Pin(RADIO_TX), rx=Pin(RADIO_RX), timeout=1000)

def command(cmd, expected):
    while radio.any():
        radio.read()
    radio.write((cmd + "\r\n").encode())
    sleep_ms(500)
    reply = radio.read() or b""
    print(cmd, reply)
    if expected not in reply:
        raise RuntimeError("Comando AT no confirmado")

def address(call, ssid, last, command_bit=False):
    return bytes([ord(c)<<1 for c in call.ljust(6)] +
                 [0x60 | (ssid<<1) | int(last) | (0x80 if command_bit else 0)])

def frame(payload):
    body = address("APRS",0,False,True) + address(CALL,SSID,True) + b"\x03\xf0" + payload
    return body + ax25_fcs(body)

def send(payload):
    levels = frame_to_nrzi_levels(frame(payload), preamble_flags=60, postamble_flags=5)
    gc.collect()
    modem.set_txd(1)
    modem.set_tx_1200()
    sleep_ms(20)
    try:
        ptt.value(0)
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
        ptt.value(1)
        modem.set_rx_1200()

def main():
    if not FREQ:
        raise ValueError("Completar FREQ antes de transmitir")
    command("AT+DMOCONNECT", b"+DMOCONNECT:0")
    command("AT+DMOSETGROUP=0,"+FREQ+","+FREQ+",0000,4,0000", b"+DMOSETGROUP:0")
    command("AT+SETFILTER=0,0,0", b"+DMOSETFILTER:0")
    for i in range(10):
        payload = ("TEST%012d" % i).encode()
        print("TX", payload)
        send(payload)
        sleep_ms(5000)

if __name__ == "__main__":
    main()
