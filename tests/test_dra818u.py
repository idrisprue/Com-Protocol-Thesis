import unittest
from lib.dra818u import DRA818U
from lib.ax25 import make_ui_frame, ax25_fcs

class FakePin:
    def value(self, value):
        self.state = value

class FakeUART:
    def __init__(self, reply):
        self.reply = reply
        self.written = []
    def any(self):
        return 0
    def read(self):
        return self.reply
    def write(self, data):
        self.written.append(data)

class TestRadio(unittest.TestCase):
    def test_ptt_and_command(self):
        pin = FakePin()
        uart = FakeUART(b"+DMOCONNECT:0")
        radio = DRA818U(uart, pin, lambda ms: None)
        self.assertEqual(pin.state, 1)
        radio.command("AT+DMOCONNECT", b"+DMOCONNECT:0")
        self.assertEqual(uart.written, [b"AT+DMOCONNECT\r\n"])
        radio.set_transmit(True)
        self.assertEqual(pin.state, 0)
        radio.set_transmit(False)
        self.assertEqual(pin.state, 1)

    def test_rejected_configuration(self):
        pin = FakePin()
        radio = DRA818U(FakeUART(b"ERROR"), pin, lambda ms: None)
        with self.assertRaises(RuntimeError):
            radio.configure("433.3000")
        self.assertEqual(pin.state, 1)

    def test_ui_command_bit(self):
        frame = make_ui_frame("APRS", 0, "NQNGND", 0, b"TEST000000000000", command_bit=True)
        self.assertEqual(frame[6] & 128, 128)
        self.assertEqual(frame[13] & 128, 0)
        self.assertEqual(frame[-2:], ax25_fcs(frame[:-2]))
