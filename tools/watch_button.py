import serial,time
with serial.Serial('COM3',115200,timeout=1) as port:
 deadline=time.monotonic()+55
 while time.monotonic()<deadline:
  data=port.read(4096)
  if data: print(data.decode('utf-8',errors='replace'),end='',flush=True)
