import os, subprocess, time, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parent
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
fallback_ssid = os.environ.get('FALLBACK_WIFI_SSID', '')
profile_xml = root / 'camera-wifi.xml'
if not profile_xml.exists():
 raise FileNotFoundError(f'Missing {profile_xml}; copy camera-wifi.example.xml and set your keyMaterial')
try:
 subprocess.run(['netsh','wlan','add','profile','filename='+str(profile_xml),'user=current'],check=True)
 subprocess.run(['netsh','wlan','connect','name=Kalem-Kamera'],check=True)
 time.sleep(8)
 for attempt in range(3):
  try:
   with opener.open('http://192.168.4.1/capture',timeout=15) as response:
    data=response.read()
    print('CAPTURE',response.status,len(data),'JPEG',data[:2].hex(),flush=True)
    (root/'camera-test.jpg').write_bytes(data)
   with opener.open('http://192.168.4.1:81/stream',timeout=15) as response:
    data=response.read(100000)
    print('STREAM',response.status,response.headers.get('Content-Type'),'bytes',len(data),'frames',data.count(b'\xff\xd8'),flush=True)
   break
  except Exception as error:
   print('ATTEMPT',attempt+1,repr(error),flush=True)
   if attempt==2: raise
   time.sleep(2)
finally:
 if fallback_ssid:
  subprocess.run(['netsh','wlan','connect','name='+fallback_ssid])
