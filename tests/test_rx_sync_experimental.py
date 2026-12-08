"""Ejecutar desde la raíz: python -m unittest discover -s tests -p test_rx_sync_experimental.py"""
import unittest
from lib.ax25_connected import make_received_frame, frame_to_nrzi_levels
from lib.ax25_rx import decode_samples

class TestSync(unittest.TestCase):
    def test_lengths_and_drift(self):
        for size in (16, 23, 32, 64):
            frame = make_received_frame("NQNGND", 0, "TEST", 0, b"\x03", b"\xf0" + b"A"*size)
            levels = frame_to_nrzi_levels(frame, preamble_flags=20, postamble_flags=3)
            for ratio in (8.0, 8.013, 7.987):
                with self.subTest(size=size, ratio=ratio):
                    samples = bytearray(levels[min(int(i/ratio),len(levels)-1)]
                                        for i in range(int(len(levels)*ratio)))
                    self.assertIn(frame, decode_samples(samples))
