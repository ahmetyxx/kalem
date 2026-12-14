import time
import serial

with serial.Serial('COM3', 115200, timeout=1) as port:
    port.dtr = False
    port.rts = True
    time.sleep(0.2)
    port.rts = False
    deadline = time.monotonic() + 16
    while time.monotonic() < deadline:
        data = port.read(4096)
        if data:
            print(data.decode('utf-8', errors='replace'), end='', flush=True)
