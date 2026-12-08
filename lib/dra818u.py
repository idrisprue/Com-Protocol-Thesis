"""Manejo de la radio: configuración y activación de transmisión."""

class DRA818U:
    def __init__(self, uart, ptt, sleep_ms):
        self.uart = uart
        self.ptt = ptt
        self.sleep_ms = sleep_ms
        self.set_transmit(False)

    def set_transmit(self, enabled):
        """PTT en bajo transmite; en alto deja de transmitir."""
        self.ptt.value(0 if enabled else 1)

    def command(self, command, expected):
        """Si la radio no confirma el comando, no seguimos."""
        while self.uart.any():
            self.uart.read()
        self.uart.write((command + "\r\n").encode())
        self.sleep_ms(500)
        reply = self.uart.read() or b""
        print(command, reply)
        if expected not in reply:
            raise RuntimeError("La radio no confirmó: " + command)
        return reply

    def configure(self, frequency):
        self.set_transmit(False)
        self.command("AT+DMOCONNECT", b"+DMOCONNECT:0")
        self.command("AT+DMOSETGROUP=0," + frequency + "," + frequency +
                     ",0000,4,0000", b"+DMOSETGROUP:0")
        # Confirmar esta respuesta con el módulo físico.
        self.command("AT+SETFILTER=0,0,0", b"+DMOSETFILTER:0")
