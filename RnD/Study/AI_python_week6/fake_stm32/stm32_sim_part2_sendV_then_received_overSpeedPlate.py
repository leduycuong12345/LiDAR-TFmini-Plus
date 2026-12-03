"""Fake STM32: sends text lines over a COM port (115200 8N1).

Usage:
    python stm32_sim.py COM12            # auto: one message every 2 s
    python stm32_sim.py COM12 --manual   # type each message yourself
    python stm32_sim.py COM13 --read     # receiver, to test the link
"""
import argparse
import itertools
import time

import serial  # pip install pyserial

# Change these to match what your real STM32 firmware sends
MESSAGES = ["-27000 cm/s \n","+270 cm/s \n","+700 cm/s \n","+330 cm/s \n","+540 cm/s \n","+27000 cm/s \n", "+14 cm/s \n","+2888888 cm/s \n", "-0 cm/s \n", "+0 cm/s \n", "0 cm/s \n"]


def send(ser, text):
    ser.write((text + "\r\n").encode("utf-8"))  # readline() needs the \n
    print("Sending V:", text)

def receiver(ser):
    """Print all lines currently waiting in the input buffer."""
    while ser.in_waiting:
        line = ser.readline().decode("utf-8", errors="replace").strip()
        if line:
            print("Overspeed plate:", line)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("port")
    p.add_argument("--manual", action="store_true")
    p.add_argument("--read", action="store_true")
    p.add_argument("--interval", type=float, default=2.0)
    args = p.parse_args()

    # serial_for_url accepts normal names like COM12 and test URLs like loop://
    with serial.serial_for_url(args.port, baudrate=115200, timeout=1, write_timeout=2) as ser:
        try:
            if args.read:
                while True:
                    line = ser.readline().decode("utf-8", errors="replace").strip()
                    if line:
                        print("RX:", line)
            elif args.manual:
                while True:
                    send(ser, input("> "))
                    time.sleep(0.2)          # give the device time to reply
                    receiver(ser)
            else:
                for msg in itertools.cycle(MESSAGES):
                    send(ser, msg)
                    time.sleep(args.interval)
                    receiver(ser)            # read replies that arrived during the wait
        except serial.SerialTimeoutException:
            print("Write timeout: is the other port of the pair open?")
        except (KeyboardInterrupt, EOFError):
            print("\nStopped")
    
    

if __name__ == "__main__":
    main()