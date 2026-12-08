"""Simple bench test: keep TXD fixed to request the high Bell 202 tone.

This file is intentionally minimal and blocking because it is only meant for
oscilloscope bring-up. It is not part of the final non-blocking protocol path.
"""

from lib.mx614 import MX614
from lib.settings import MODEM_PINS

from time import sleep


def main():
    mx = MX614(*MODEM_PINS)

    mx.set_tx_1200()
    mx.set_txd(0)

    print("MX614 constant tone test")
    print("Mode pins: M0=1, M1=0")
    print("TXD fixed at 0")
    print("Expected tone: approximately 2200 Hz if the current assumption is correct")
    print("RDY =", mx.read_rdy())
    print("DET =", mx.read_det())

    while True:
        sleep(1)


if __name__ == "__main__":
    main()
